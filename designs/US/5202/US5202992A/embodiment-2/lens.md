# Zoom lens, 12 elements, 7.2 to 41.586 mm, f/1.64 to 2.5

- lens: US5202992A/embodiment-2
- source: US5202992A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 41.586
- f_number: 1.64 to 2.5
- half_field_deg: 25.73 to 4.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 12 elements and 2
aspheric surfaces. The focal length is 7.2 to 41.586 mm at f/1.64 to 2.5, with a half field of 25.73
to 4.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 1.64 | 25.73 | 1 | 16.4 | 4.435 | 5.482 | 2 |
| 2 | 23.44 | not given | not given | 11.2 | 6.2 | 3.576 | 6.341 | 2.004015 |
| 3 | 41.586 | 2.5 | 4.53 | 15.4 | 2 | 7.929 | 1.988 | 1.987003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.16 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 20.559 | 3.8 | 1.51633 / 64.1 | element 2 |
| 3 | -52.078 | 0.2 | air |  |
| 4 | 14.969 | 2 | 1.62299 / 58.2 | element 3 |
| 5 | 29.888 | d5 | air |  |
| 6 | 17.371 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 6.936 | 2.5 | air |  |
| 8 | -9.693 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 9.693 | 1.7 | 1.84666 / 23.9 | element 6 |
| 10 | -731.264 | d10 | air |  |
| 11 | 12.034 | 1.8 | 1.6968 / 55.5 | element 7, asphere |
| 12 | 26.827 | d12 | air |  |
| 13 | -2254.231 | 1.8 | 1.62299 / 58.2 | element 8 |
| 14 | -17.613 | 0.53 | air |  |
| 15 | 23.171 | 0.77 | 1.84666 / 23.9 | element 9 |
| 16 | 8.105 | 3.1 | 1.6968 / 55.5 | element 10 |
| 17 | -45.839 | d17 | air |  |
| 18 | -50 | 1.8 | 1.492 / 57 | element 11, asphere |
| 19 | -42.434 | 1.64 | air |  |
| 20 | infinity | 4 | 1.51633 / 64.1 | element 12 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.7436 | -4.58301E-05 | 8.89371E-08 | -5.39137E-09 | 1.23221E-10 |
| 18 | 4.00867 | -7.82756E-05 | 4.95936E-07 | -2.91924E-08 | 2.94816E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2 | mm | 0.03 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 23.44 | mm | 0.0938 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- K of surface 11 is printed as 1.74360. Used here: -1.74360. With the printed sign rays that enter
  parallel to the axis miss the focus by up to 5 mm in the wide-angle position, with the minus sign
  by less than 0.1 mm.
- The longest focal length is printed as 40.34 mm; the table gives 41.59 mm. The image stays where
  it is and the rays come together, so the table is taken as right and the printed value is not
  compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
