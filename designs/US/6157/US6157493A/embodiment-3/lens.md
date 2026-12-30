# Zoom lens, 13 elements, 1 to 10 mm, f/2.8 to 3.2

- lens: US6157493A/embodiment-3
- source: US6157493A
- example: Tables 9 to 12 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 2.8 to 3.2
- half_field_deg: 28.5 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 1 to 10 mm at f/2.8 to 3.2, with a half field of 28.5 to 2.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 28.5 | 0.2483 | 3.6623 | 1.2489 | 0.8778 | 0.4375699 |
| 2 | 5.21 | not given | not given | 2.8246 | 1.0861 | 0.3979 | 1.7288 | 0.4377026 |
| 3 | 10 | 3.2 | 2.9 | 3.4761 | 0.4346 | 0.9359 | 1.1908 | 0.4375656 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1262 | 0.2631 | 1.7552 / 27.5 | element 1 |
| 2 | 5.8205 | 1.4715 | 1.5168 / 64.2 | element 2 |
| 3 | -25.8687 | 0.0466 | air |  |
| 4 | 4.9077 | 0.9625 | 1.5168 / 64.2 | element 3 |
| 5 | 29.1023 | 0.0466 | air |  |
| 6 | 4.7313 | 0.5576 | 1.5168 / 64.2 | element 4 |
| 7 | 9.0158 | d7 | air |  |
| 8 | 10.7508 | 0.1863 | 1.835 / 43 | element 5 |
| 9 | 1.3288 | 0.5963 | air |  |
| 10 | -1.7138 | 0.4656 | 1.713 / 53.9 | element 6 |
| 11 | 1.989 | 0.3633 | 1.84666 / 23.8 | element 7 |
| 12 | -24.4483 | d12 | air |  |
| 13 | infinity | 0.3104 | air | stop |
| 14 | 2.3458 | 0.5478 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -1.6063 | 0.2794 | 1.835 / 43 | element 9 |
| 16 | -5.0428 | d16 | air |  |
| 17 | 3.1363 | 0.1397 | 1.834 / 37.3 | element 10 |
| 18 | 1.4096 | 0.4939 | 1.58913 / 61.3 | element 11 |
| 19 | -4.0546 | d19 | air | asphere |
| 20 | infinity | 0.1863 | 1.62004 / 36.3 | element 12 |
| 21 | 0.9313 | 0.6985 | 1.62041 / 60.3 | element 13 |
| 22 | infinity | 0.3 | air |  |
| 23 | infinity | 0.603 | 1.5168 / 64.2 | filter |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | -4.004E-03 | 3.572E-03 |
| 19 | 0 | 1.426E-02 | 7.222E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Tables 9 to 12 in text.md |
| f_2 | focal length | position 2 | 5.21 | mm | 0.004 | printed | Tables 9 to 12 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.004 | printed | Tables 9 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed lengths are for a focal length of 1 at the wide end.
- The patent does not print the space between the last lens and the filter. It is set to 0.3 here;
  it changes neither the focal lengths nor the sharpness on the axis much. With it the picture lies
  at the same place in all three positions.
- The index of the glass of radius 6 is printed as 1.52680. It is taken as 1.51680: the Abbe number
  64.2 is that of the glass 1.51680 in the same table, and only so do the three printed focal
  lengths follow and does the picture stay in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
