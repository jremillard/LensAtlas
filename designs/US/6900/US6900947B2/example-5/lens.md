# Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.4 to 4.88

- lens: US6900947B2/example-5
- source: US6900947B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.4 to 4.88
- half_field_deg: 32.89
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 12 elements and 5
aspheric surfaces. The focal length is 4.8 to 14.4 mm at f/2.4 to 4.88, with a half field of 32.89
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.4 | 32.89 | 14.836 | 0.726 | 6.703 | 1.00618 |
| 2 | 8.3 | 3.48 | not given | 7.674 | 11.724 | 2.867 | 0.9941175 |
| 3 | 14.4 | 4.88 | not given | 0.6 | 21.069 | 0.595 | 1.030663 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.302 | 0.7 | 1.77377 / 47.17 | element 1, asphere |
| 2 | 5.33 | 2.312 | air | asphere |
| 3 | infinity | 7.3 | 1.84666 / 23.78 | element 2 |
| 4 | infinity | 1.058 | air |  |
| 5 | -10.423 | 0.7 | 1.67003 / 47.2 | element 3 |
| 6 | 12.817 | 2.059 | 1.834 / 37.34 | element 4 |
| 7 | -14.332 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 6.792 | 1.764 | 1.7433 / 49.33 | element 5, asphere |
| 10 | -63.33 | 2.457 | 1.56883 / 56.04 | element 6 |
| 11 | -138.507 | 0.7 | 1.7552 / 27.53 | element 7 |
| 12 | 5.578 | 0.831 | air |  |
| 13 | 17.227 | 1.267 | 1.713 / 53.94 | element 8 |
| 14 | -23.244 | d14 | air |  |
| 15 | -11.747 | 0.7 | 1.6727 / 32.17 | element 9 |
| 16 | -169.983 | 0.2 | air |  |
| 17 | 9.384 | 2.179 | 1.522 / 52.2 | element 10, asphere |
| 18 | -13.516 | d18 | air | asphere |
| 19 | infinity | 1.4 | 1.54426 / 69.6 | filter or cover glass, element 11 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 | filter or cover glass, element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.7232E-05 | 3.9408E-06 | -1.4135E-07 | 2.1831E-09 |
| 2 | 0 | -3.4005E-04 | -5.4077E-06 | 1.1468E-07 | -2.6766E-08 |
| 9 | 0 | -1.8052E-04 | -1.3514E-06 | -1.5509E-07 | 3.5394E-09 |
| 17 | 0 | 3.5361E-04 | 1.8176E-05 | 1.3001E-06 | 9.9636E-08 |
| 18 | 0 | 7.0533E-04 | 3.9821E-05 | -1.9361E-06 | 3.3293E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.0332 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
