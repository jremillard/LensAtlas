# Zoom lens, 5 elements, 2.1617 to 6.269 mm, f/2.5612 to 5.6

- lens: US7050241B2/example-1
- source: US7050241B2
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.1617 to 6.269
- f_number: 2.5612 to 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens apparatus". It has 5
elements and 5 aspheric surfaces. The focal length is 2.1617 to 6.269 mm at f/2.5612 to 5.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 2.1617 | 2.5612 | 5.301 | 0.5 | 0.697 | 0.4985561 |
| 2 | 3.9337 | 4.0482 | 3.003 | 3.245 | 0.249 | 0.509048 |
| 3 | 6.269 | 5.6 | 0.925 | 5.447 | 0.125 | 0.4639832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.64187 | 5.169129 | 1.5251 / 56.3412 | element 1, asphere |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 4.47779 | 0.840968 | 1.78831 / 47.3175 | element 2, asphere |
| 5 | -8.04192 | 0.860871 | air | asphere |
| 6 | 16.16451 | 0.803065 | 1.78831 / 47.3175 | element 3 |
| 7 | -6.60765 | 0.108128 | air |  |
| 8 | -25.58769 | 0.8 | 1.7985 / 22.6012 | element 4 |
| 9 | 1.84639 | d9 | air |  |
| 10 | 4.40972 | 1.041193 | 1.5251 / 56.3412 | element 5, asphere |
| 11 | -2.07966 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.1988 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.787E-03 | 1.742E-04 | -2.66E-05 | 1.333E-06 |
| 4 | 0 | -1.113E-02 | 3.022E-03 | -3.976E-03 | 0 |
| 5 | 0 | -4.733E-03 | 6.366E-04 | -2.595E-03 | 0 |
| 10 | 0 | 2.244E-02 | -1.338E-02 | 1.181E-03 | 3.759E-04 |
| 11 | 0 | 9.392E-02 | -3.677E-02 | 7.253E-02 | -1.428E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.1617 | mm | 0.00865 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 3.9337 | mm | 0.0157 | printed | Example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 6.269 | mm | 0.0251 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
