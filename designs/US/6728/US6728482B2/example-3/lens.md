# Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.67

- lens: US6728482B2/example-3
- source: US6728482B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2 to 3.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 10 elements and 5 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2 to 3.67. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2 | 1.5 | 11.235 | 2.612 | 2.934 | 0.7502327 |
| 2 | 7.9 | 2.81 | 3.16 | 4.91 | 8.56 | 1.651 | 0.7499292 |
| 3 | 12.9 | 3.67 | 1.5 | 1.331 | 14.167 | 1.283 | 0.7496631 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.797 | 0.8 | 1.58913 / 61.11 | element 1 |
| 2 | 7.557 | 2.7 | air |  |
| 3 | infinity | 8.009 | 1.84666 / 23.82 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | -26.368 | 0.8 | 1.48749 / 70.44 | element 3 |
| 6 | 4.708 | 0.518 | air | asphere |
| 7 | 5.361 | 2.154 | 1.85 / 40.04 | element 4 |
| 8 | 10.802 | d8 | air | asphere |
| 9 | infinity | 0.65 | air | stop |
| 10 | 6.699 | 4 | 1.7545 / 51.57 | element 5 |
| 11 | -9.744 | 0.01 | 1.514 / 42.83 | element 6 |
| 12 | -9.744 | 0.8 | 1.7985 / 22.6 | element 7 |
| 13 | 67.53 | 0.537 | air |  |
| 14 | 28.497 | 0.8 | 1.5834 / 30.23 | element 8 |
| 15 | 18.947 | d15 | air | asphere |
| 16 | -30.752 | 4.2 | 1.5251 / 56.38 | element 9, asphere |
| 17 | -5.241 | d17 | air | asphere |
| 18 | infinity | 1.5 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.0145481E-03 | -7.2075706E-05 | -1.9174089E-06 | -4.6087898E-08 |
| 8 | 0 | 7.0130028E-04 | 4.6972417E-05 | 3.3943302E-06 | 0 |
| 15 | 0 | 1.4752106E-03 | 5.5770047E-05 | -1.08453E-06 | 4.4294001E-07 |
| 16 | 0 | -1.8942226E-03 | 6.9566995E-05 | -1.3206893E-05 | 7.3140343E-07 |
| 17 | 0 | 7.4167453E-04 | -1.6789975E-05 | 1.40742E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.0316 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text breaks some numbers of the aspheric terms by spaces (-0.1 8942226E-02); they are joined
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
