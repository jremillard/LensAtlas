# Zoom lens, 6 elements, 23.1 to 66.078 mm, f/5.64 to 8.56

- lens: US6014266A/embodiment-1
- source: US6014266A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 23.1 to 66.078
- f_number: 5.64 to 8.56
- half_field_deg: 35.95 to 14.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens focusing system and method". It has 6
elements and 2 aspheric surfaces. The focal length is 23.1 to 66.078 mm at f/5.64 to 8.56, with a
half field of 35.95 to 14.31 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 23.1 | 5.64 | 35.95 | 1.2 | 8.958 | 6.241 |
| 2 | 28.177 | 6.59 | 30.51 | 3.477 | 7.221 | 10.118 |
| 3 | 33.888 | 6.29 | 26.095 | 6.395 | 5.825 | 13.929 |
| 4 | 42.33 | 6.39 | 21.49 | 8.027 | 4.327 | 20.29 |
| 5 | 53.09 | 7.73 | 17.52 | 9.62 | 3.041 | 28.198 |
| 6 | 66.078 | 8.56 | 14.31 | 10.8 | 2.001 | 37.794 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.6478 | 0.9 | 1.7495 / 35.19 | element 1 |
| 2 | -26.5152 | 0.4 | air |  |
| 3 | 36.1394 | 2.1 | 1.48749 / 70.45 | element 2 |
| 4 | -18.9401 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -5.8986 | 0.9 | 1.744 / 45 | element 3 |
| 7 | -9.5712 | 0.1 | air |  |
| 8 | 79.3344 | 3.1 | 1.5145 / 63.05 | element 4 |
| 9 | -6.8265 | d9 | air | asphere |
| 10 | -28.65 | 2 | 1.66547 / 55.18 | element 5, asphere |
| 11 | -21.3549 | 2.4 | air |  |
| 12 | -8.987 | 0.9 | 1.6935 / 53.75 | element 6 |
| 13 | -583.715 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.5 | 1.4607E-04 | 1.7661E-06 | -1.5706E-07 | 4.433E-09 |
| 10 | 0.5 | 1.438E-04 | 7.4E-07 | -1.7E-08 | 2.56E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.1 | mm | 0.0924 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.241 | mm | 0.025 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 28.177 | mm | 0.113 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.118 | mm | 0.0405 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 33.888 | mm | 0.136 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.929 | mm | 0.0557 | printed | the lens table of Embodiment 1 |
| f_4 | focal length | position 4 | 42.33 | mm | 0.169 | printed | the lens table of Embodiment 1 |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 20.29 | mm | 0.0812 | printed | the lens table of Embodiment 1 |
| f_5 | focal length | position 5 | 53.09 | mm | 0.212 | printed | the lens table of Embodiment 1 |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 28.198 | mm | 0.113 | printed | the lens table of Embodiment 1 |
| f_6 | focal length | position 6 | 66.078 | mm | 0.264 | printed | the lens table of Embodiment 1 |
| bf_6 | paraxial focus from the last surface of the table | position 6 | 37.794 | mm | 0.151 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06014266-1.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
