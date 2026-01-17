desired_output = b""
with open("string_dump.bin", "rb") as filename:
    desired_output += filename.read()

def second(base_x, base_y, width, height, direction):
    img=b"\xbd\xaa"
    img+= base_x + base_y + width + height
    start_index = base_y[0] * 0x41 + base_x[0]
        
    i = start_index
    if direction == "h":
        red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
        red_byte = int(red).to_bytes(1, 'big')
        img += red_byte

        green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
        green_byte = int(green).to_bytes(1, 'big')
        img += green_byte

        blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
        blue_byte = int(blue).to_bytes(1, 'big')
        img += blue_byte

        img += desired_output[19 + i*24].to_bytes(1, 'big')
        i += 1
        while (i % 0x41 != 0):

            red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
            red_byte = int(red).to_bytes(1, 'big')
            img += red_byte

            green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
            green_byte = int(green).to_bytes(1, 'big')
            img += green_byte

            blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
            blue_byte = int(blue).to_bytes(1, 'big')
            img += blue_byte

            img += desired_output[19 + i*24].to_bytes(1, 'big')

            i += 1
    if direction == "v":
        red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
        red_byte = int(red).to_bytes(1, 'big')
        img += red_byte

        green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
        green_byte = int(green).to_bytes(1, 'big')
        img += green_byte

        blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
        blue_byte = int(blue).to_bytes(1, 'big')
        img += blue_byte

        img += desired_output[19 + i*24].to_bytes(1, 'big')
        j = base_y[0] + 1
        i += 0x41
        while (j < 0x15):

            red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
            red_byte = int(red).to_bytes(1, 'big')
            img += red_byte

            green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
            green_byte = int(green).to_bytes(1, 'big')
            img += green_byte

            blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
            blue_byte = int(blue).to_bytes(1, 'big')
            img += blue_byte

            img += desired_output[19 + i*24].to_bytes(1, 'big')

            i += 0x41
            j += 1
    if direction == "x":
        for row in range(height[0]):
            i = start_index + row*0x41
            width_edge = i + width[0]
            while (i < width_edge):
                red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
                red_byte = int(red).to_bytes(1, 'big')
                img += red_byte

                green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
                green_byte = int(green).to_bytes(1, 'big')
                img += green_byte

                blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
                blue_byte = int(blue).to_bytes(1, 'big')
                img += blue_byte

                img += desired_output[19 + i*24].to_bytes(1, 'big')
                i += 1
    print(img)
    return img


# img=b""
#for i in range(pixels):
letters = desired_output.count(b"[38;2;")
print(letters)
# for i in range(letters):
#     red = chr(desired_output[7 + i*24]) + chr(desired_output[8 + i*24]) + chr(desired_output[9 + i*24])
#     red_byte = int(red).to_bytes(1, 'big')
#     img += red_byte

#     green = chr(desired_output[11 + i*24]) + chr(desired_output[12 + i*24]) + chr(desired_output[13 + i*24])
#     green_byte = int(green).to_bytes(1, 'big')
#     img += green_byte

#     blue = chr(desired_output[15 + i*24]) + chr(desired_output[16 + i*24]) + chr(desired_output[17 + i*24])
#     blue_byte = int(blue).to_bytes(1, 'big')
#     img += blue_byte

#     img += desired_output[19 + i*24].to_bytes(1, 'big')

with open("hello.cimg", "wb") as file:
    file.write(b"cIMG" + b"\x03" + b"\x00"*1 + b"\x41"  + b"\x15"  +  b"\x07\x00\x00\x00"   +  second(b"\x00", b"\x00", b"\x41", b"\x01", "h") + second(b"\x00", b"\x00", b"\x01", b"\x15", "v") 
                                                                                            +  second(b"\x00", b"\x14", b"\x41", b"\x01", "h") + second(b"\x40", b"\x00", b"\x01", b"\x15", "v")
                                                                                            +  second(b"\x14", b"\x05", b"\x06", b"\x04", "x") + second(b"\x36", b"\x07", b"\x08", b"\x05", "x")
                                                                                            +  second(b"\x27", b"\x0c", b"\x0f", b"\x05", "x"))
