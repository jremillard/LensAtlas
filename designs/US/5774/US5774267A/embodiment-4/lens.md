# Zoom lens, 14 elements, 27.526 to 55 mm, f/2.9

- lens: US5774267A/embodiment-4
- source: US5774267A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 27.526 to 55
- f_number: 2.9
- half_field_deg: 37.45 to 21.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 27.526 to 55 mm at f/2.9, with a half field of 37.45 to 21.25 degrees.
The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14, the front of the third group.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d13 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | infinity | 2.9 | 37.45 | 44.131 | 6.651 | 5.452 | 15.036 | 38.55 |
| 2 | 45 | infinity | 2.9 | not given | 18.925 | 6.651 | 13.733 | 9.985 | 45.415 |
| 3 | 55 | infinity | 2.9 | 21.25 | 10.834 | 6.651 | 17.606 | 7.764 | 51.402 |
| 4 | 27.526 | 427.604 | not given | not given | 48.087 | 2.695 | 5.452 | 15.036 | 38.54865 |
| 5 | 42.223 | 443.078 | not given | not given | 23.068 | 2.509 | 13.733 | 9.985 | 45.44342 |
| 6 | 50.907 | 443.784 | not given | not given | 15.22 | 2.267 | 17.606 | 7.764 | 51.45538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.335 | 3 | 1.603 / 65.42 | element 1 |
| 2 | 29.816 | 11.5 | air |  |
| 3 | -672.667 | 2.4 | 1.603 / 65.42 | element 2 |
| 4 | 40.35 | 0.1 | air | asphere |
| 5 | 40.436 | 4.2 | 1.86074 / 23.01 | element 3 |
| 6 | 58.651 | d6 | air |  |
| 7 | 41.147 | 1.6 | 1.86074 / 23.01 | element 4 |
| 8 | 26.873 | 7.5 | 1.5186 / 69.98 | element 5 |
| 9 | -272.748 | d9 | air |  |
| 10 | 137.583 | 3.6 | 1.603 / 65.42 | element 6 |
| 11 | -127.621 | 0.1 | air |  |
| 12 | 39.423 | 4.2 | 1.62041 / 60.14 | element 7 |
| 13 | 92.872 | d13 | air |  |
| 14 | -36.353 | 2.6 | 1.86074 / 23.01 | element 8 |
| 15 | -25.024 | 1.4 | 1.49782 / 82.52 | element 9 |
| 16 | 1526.942 | 1.8 | air |  |
| 17 | -493.881 | 1.4 | 1.51835 / 60.23 | element 10 |
| 18 | 52.468 | d18 | air | asphere |
| 19 | 190.478 | 1.4 | 1.86074 / 23.01 | element 11 |
| 20 | 44.48 | 6 | 1.49782 / 82.52 | element 12 |
| 21 | -43.612 | 0.1 | air |  |
| 22 | 61.373 | 3.8 | 1.6968 / 55.6 | element 13 |
| 23 | -143.833 | 6 | air |  |
| 24 | -29.577 | 2 | 1.80454 / 39.61 | element 14 |
| 25 | -38.903 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.3101 | -2.7453E-07 | -1.1797E-10 | -9.9315E-13 | 5.9137E-16 |
| 18 | -5.7915 | 0 | 0 | -4.4142E-11 | 6.5813E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.55 | mm | 0.1734 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.415 | mm | 0.27 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.402 | mm | 0.33 | printed | Fourth Embodiment in text.md |
| magnification_4 | magnification | position 4 | -0.06 |  | 0.0004 | printed | Fourth Embodiment in text.md |
| magnification_5 | magnification | position 5 | -0.0913 |  | 0.0005478 | printed | Fourth Embodiment in text.md |
| magnification_6 | magnification | position 6 | -0.1118 |  | 0.0006708 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is between the second and the third lens group. The front of the
  third group is used; in embodiments 3 and 5 the stop is 2.8 mm in front of the group behind it.
- The radius of surface 9 is printed as -242.748. Used here: -272.748. With this one digit all three
  focal lengths, the image distances and the near positions come out as printed (before: 28.74,
  44.65 and 54.49 mm).
- The twin patent US5847875A prints the radius of surface 14 as 36.353 without the minus sign.
- At the near positions the traced image is up to 0.05 mm from the printed plane, and the
  magnification 0.8 percent larger than printed; at infinity all fits within 0.002 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
