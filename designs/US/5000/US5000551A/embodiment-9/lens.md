# Zoom lens, 13 elements, 36.0325 to 103.0097 mm, f/3.5 to 4.5

- lens: US5000551A/embodiment-9
- source: US5000551A
- example: Table 9 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0325 to 103.0097
- f_number: 3.5 to 4.5
- half_field_deg: 32.35 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 36.0325 to 103.0097 mm at f/3.5 to 4.5, with a half field of 32.35 to
11.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0325 | 3.5 | 32.35 | 1.4211 | 14.9469 | 8.8131 | 41.8181 |
| 2 | 60.0339 | not given | not given | 12.2669 | 8.8594 | 7.4442 | 51.6619 |
| 3 | 103.0097 | 4.5 | 11.4 | 22.9764 | 2.8484 | 7.0842 | 60.1462 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.146 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 59.914 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -129.995 | 0.1 | air |  |
| 4 | 34.324 | 3.8 | 1.6516 / 58.5 | element 3 |
| 5 | 58.817 | d5 | air |  |
| 6 | 48.701 | 1.5 | 1.67025 / 57.5 | element 4, asphere |
| 7 | 12.637 | 5.1 | air |  |
| 8 | -24.441 | 1.1 | 1.7481 / 52.3 | element 5 |
| 9 | 34.076 | 2.3 | 1.86074 / 23 | element 6 |
| 10 | 155.098 | 0.1 | air |  |
| 11 | 27.849 | 1.9 | 1.80458 / 25.5 | element 7 |
| 12 | 55.884 | d12 | air |  |
| 13 | 40.866 | 3.5 | 1.5186 / 69.9 | element 8 |
| 14 | -42.729 | 0.1 | air |  |
| 15 | 22.791 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -20.659 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 76.686 | d17 | air |  |
| 18 | -10952.961 | 4.5 | 1.65844 / 50.8 | element 11 |
| 19 | -23.332 | 0.1 | air |  |
| 20 | 79.5 | 3.3 | 1.6228 / 57 | element 12 |
| 21 | -51.786 | 2.4 | air |  |
| 22 | -19.555 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -297.866 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.743E-06 | -6.955E-08 | 5.633E-10 | -2.637E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0325 | mm | 0.144 | printed | Table 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.8181 | mm | 0.216195 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 60.0339 | mm | 0.24 | printed | Table 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.6619 | mm | 0.3602034 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 103.0097 | mm | 0.412 | printed | Table 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.1462 | mm | 0.6180582 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the iris is between the second and the third lens group. The space there
  changes with zooming and the place is not printed; surface 13, the front of the third group, is
  taken.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
