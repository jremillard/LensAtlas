# Zoom lens, 8 elements, 39.9028 to 152.0185 mm, f/5 to 12

- lens: US6271973B1/embodiment-7
- source: US6271973B1
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.9028 to 152.0185
- f_number: 5 to 12
- half_field_deg: 27.47 to 7.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 39.9028 to 152.0185 mm at f/5 to 12, with a
half field of 27.47 to 7.87 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.9028 | 5 | 27.47 | 1.3 | 17.0189 | 11.265 |
| 2 | 61.0692 | 7.08 | 18.745 | 5.7231 | 10.903 | 26.677 |
| 3 | 98.8733 | 9.77 | 11.95 | 13.8726 | 5.4539 | 49.2537 |
| 4 | 152.0185 | 12 | 7.87 | 23.2642 | 0.8 | 73.6455 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.7195 | 3.5 | 1.497 / 81.61 | element 1 |
| 2 | -34.8488 | 0.8 | 1.8061 / 33.27 | element 2 |
| 3 | -63.1956 | d3 | air |  |
| 4 | -15.7708 | 0.8 | 1.8061 / 33.27 | element 3 |
| 5 | 6.6332 | 3.5 | 1.74077 / 27.76 | element 4 |
| 6 | -31.9168 | 1 | air |  |
| 7 | infinity | 1.75 | air | stop |
| 8 | 75.5596 | 3.7 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -7.2147 | 0.8 | 1.69895 / 30.05 | element 6 |
| 10 | -10.6354 | d10 | air |  |
| 11 | -216.2687 | 2.9 | 1.68893 / 31.16 | element 7, asphere |
| 12 | -33.118 | 4.45 | air | asphere |
| 13 | -11.9712 | 1 | 1.755 / 52.32 | element 8 |
| 14 | 1000 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 8.1298 | -3.3257E-05 | 5.7195E-07 | -2.8183E-09 | 5.8819E-10 |
| 11 | 0 | 3.0266E-05 | -2.8135E-07 | 7.8161E-09 | -1.2159E-10 |
| 12 | 0 | -1.2413E-05 | -4.7288E-07 | 9.4495E-09 | -1.3066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9028 | mm | 0.16 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.265 | mm | 0.2394168 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 61.0692 | mm | 0.244 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.677 | mm | 0.3664152 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 98.8733 | mm | 0.395 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.2537 | mm | 0.5932398 | printed | Embodiment 7 in text.md |
| f_4 | focal length | position 4 | 152.0185 | mm | 0.608 | printed | Embodiment 7 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 73.6455 | mm | 0.912111 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent repeats this table as example 10. C_8 of surface 12 is printed with a minus sign here
  and a plus sign there; with the plus sign, as in the other examples, the light meets in one point.
  The second image distance is 26.670 here and 26.677 there; the lens gives 26.678. Radius 9 is
  -7.2147 here and -7.2417 there; -7.2147 gives the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
