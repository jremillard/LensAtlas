# Zoom lens, 13 elements, 36.0362 to 103.0141 mm, f/3.6 to 4.6

- lens: US5000551A/embodiment-4
- source: US5000551A
- example: Table 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0362 to 103.0141
- f_number: 3.6 to 4.6
- half_field_deg: 32.35 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 36.0362 to 103.0141 mm at f/3.6 to 4.6, with a half field of 32.35 to
11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0362 | 3.6 | 32.35 | 1.7713 | 14.484 | 9.1067 | 41.2895 |
| 2 | 60.1034 | not given | not given | 12.6171 | 8.3965 | 7.7378 | 51.0141 |
| 3 | 103.0141 | 4.6 | 11.4 | 23.3266 | 2.3855 | 7.3778 | 59.0757 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.956 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 54.213 | 0.5 | air |  |
| 3 | 53.257 | 7.3 | 1.5186 / 69.9 | element 2 |
| 4 | -134.947 | 0.1 | air |  |
| 5 | 33.368 | 3.8 | 1.6968 / 55.6 | element 3 |
| 6 | 50.215 | d6 | air |  |
| 7 | 74.98 | 1.5 | 1.6968 / 55.6 | element 4, asphere |
| 8 | 12.95 | 5.1 | air |  |
| 9 | -24.122 | 1.2 | 1.6968 / 55.6 | element 5 |
| 10 | 116.302 | 0.2 | air |  |
| 11 | 29.623 | 3.3 | 1.80458 / 25.5 | element 6 |
| 12 | -79.429 | 1.2 | 1.84042 / 43.3 | element 7 |
| 13 | 162.147 | d13 | air |  |
| 14 | 42.225 | 3.5 | 1.5168 / 64.1 | element 8 |
| 15 | -42.225 | 0.1 | air |  |
| 16 | 21.79 | 6.2 | 1.50137 / 56.4 | element 9 |
| 17 | -21.79 | 3 | 1.80384 / 33.9 | element 10 |
| 18 | 66.364 | d18 | air |  |
| 19 | 1646.746 | 4.5 | 1.6172 / 54 | element 11 |
| 20 | -23.205 | 0.1 | air |  |
| 21 | 61.237 | 3.3 | 1.6516 / 58.5 | element 12 |
| 22 | -61.237 | 2.4 | air |  |
| 23 | -20.217 | 1.2 | 1.79631 / 40.9 | element 13 |
| 24 | -1314.012 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.862E-06 | -8.809E-08 | 7.091E-10 | -2.741E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0362 | mm | 0.144 | printed | Table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.2895 | mm | 0.2162172 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 60.1034 | mm | 0.24 | printed | Table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.0141 | mm | 0.3606204 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 103.0141 | mm | 0.412 | printed | Table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.0757 | mm | 0.6180846 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the iris is between the second and the third lens group. The space there
  changes with zooming and the place is not printed; surface 14, the front of the third group, is
  taken.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
