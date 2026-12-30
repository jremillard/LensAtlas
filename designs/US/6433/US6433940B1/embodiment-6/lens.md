# Zoom lens, 10 elements, 39.00131 to 154.972 mm, f/5.07 to 12.4

- lens: US6433940B1/embodiment-6
- source: US6433940B1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.00131 to 154.972
- f_number: 5.07 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 39.00131 to 154.972 mm at f/5.07 to 12.4. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d18 |
|---|---|---|---|---|---|
| 1 | 39.00131 | 5.07 | 2.42919 | 13.07736 | 8.50048 |
| 2 | 77.99475 | 7.93 | 12.47865 | 6.48724 | 29.49424 |
| 3 | 154.97196 | 12.4 | 17.14445 | 2.5 | 71.39986 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.282 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -120.9191 | 0.2 | air |  |
| 3 | 22.8989 | 2.6969 | 1.497 / 81.54 | element 2 |
| 4 | -293.2573 | d4 | air |  |
| 5 | -18.495 | 1.2226 | 1.8044 / 39.59 | element 3 |
| 6 | 12.9349 | 3.6678 | 1.7552 / 27.51 | element 4 |
| 7 | -50.3791 | 0.5546 | air |  |
| 8 | infinity | 2.8591 | air | stop |
| 9 | 16.987 | 2.6078 | 1.80809 / 22.76 | element 5 |
| 10 | 10.5546 | 3.973 | 1.51633 / 64.14 | element 6 |
| 11 | -16.4665 | d11 | air | asphere |
| 12 | -30.5029 | 0.25 | 1.52288 / 52.5 | element 7, asphere |
| 13 | -39.6951 | 1 | 1.7725 / 49.6 | element 8 |
| 14 | 235.628 | 0.2 | air |  |
| 15 | 47.5727 | 3.0797 | 1.80809 / 22.76 | element 9 |
| 16 | -115.6313 | 3.929 | air |  |
| 17 | -15.082 | 1.5 | 1.7725 / 49.6 | element 10 |
| 18 | -8611.4904 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.0134 | 3.5513E-05 | -3.5589E-07 | 1.3077E-08 | -2.3711E-10 |
| 12 | -1.1562 | 5.3599E-05 | 1.8661E-07 | -1.5844E-09 | 1.0255E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.00131 | mm | 0.156 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.50048 | mm | 0.23400786 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 77.99475 | mm | 0.312 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.49424 | mm | 0.4679685 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 154.97196 | mm | 0.62 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.39986 | mm | 0.92983176 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last coefficient of surface 12 is printed as "1.0255 x 10^-1". It is read as 1.0255e-11, the
  size it has in the other embodiments.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.005 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
