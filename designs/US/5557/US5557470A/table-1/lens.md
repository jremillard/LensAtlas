# Zoom lens, 14 elements, 36.0001 to 103.1251 mm, f/3.59 to 4.6

- lens: US5557470A/table-1
- source: US5557470A
- example: Table 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0001 to 103.1251
- f_number: 3.59 to 4.6
- half_field_deg: 32 to 11.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 1
aspheric surface. The focal length is 36.0001 to 103.1251 mm at f/3.59 to 4.6, with a half field of
32 to 11.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0001 | 3.59 | 32 | 2.4977 | 16.1129 | 6.1968 | 41.776 |
| 2 | 62.5002 | not given | not given | 14.1939 | 9.483 | 3.4099 | 51.8087 |
| 3 | 103.1251 | 4.6 | 11.35 | 23.5059 | 3.7588 | 1.9262 | 59.9252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.25 | 2.125 | 1.86074 / 23 | element 1 |
| 2 | 70.316 | 7.5 | 1.5168 / 64.1 | element 2 |
| 3 | -120.301 | 0.125 | air |  |
| 4 | 41.828 | 4.625 | 1.7481 / 52.3 | element 3 |
| 5 | 97.101 | d5 | air |  |
| 6 | 42.108 | 1.5 | 1.67025 / 57.5 | element 4, asphere |
| 7 | 13.749 | 5.5 | air |  |
| 8 | -24.966 | 1.25 | 1.7481 / 52.3 | element 5 |
| 9 | 26.588 | 2.625 | 1.86074 / 23 | element 6 |
| 10 | 127.623 | 0.125 | air |  |
| 11 | 27.724 | 1.875 | 1.80458 / 25.5 | element 7 |
| 12 | 40.214 | d12 | air |  |
| 13 | 36.425 | 5.5 | 1.51835 / 60.3 | element 8 |
| 14 | -16.625 | 1.25 | 1.80384 / 33.9 | element 9 |
| 15 | -35.229 | d15 | air |  |
| 16 | 19.626 | 6.125 | 1.50137 / 56.5 | element 10 |
| 17 | -35.873 | 3 | 1.79631 / 40.9 | element 11 |
| 18 | 41.528 | 5.125 | air |  |
| 19 | 97.121 | 4.875 | 1.65844 / 50.8 | element 12 |
| 20 | -27.372 | 0.125 | air |  |
| 21 | 83.032 | 3.375 | 1.62041 / 60.1 | element 13 |
| 22 | -83.032 | 3.25 | air |  |
| 23 | -17.675 | 1.25 | 1.79631 / 40.9 | element 14 |
| 24 | -74.453 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.224E-06 | -4.205E-08 | 2.705E-10 | -1.013E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0001 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.776 | mm | 0.2160006 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 62.5002 | mm | 0.25 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.8087 | mm | 0.3750012 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 103.1251 | mm | 0.413 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.9252 | mm | 0.6187506 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop in the third lens group, in front of its cemented lens (surface 13), and
  does not print its distance. It moves with this group.
- The conic constant is printed as 1 for a sphere; K = 0 here.
- The radius of surface 21 is printed as -83.032, the same as surface 22. Used here: 83.032. The
  other two examples have a lens with two convex surfaces there, and with the plus sign all three
  focal lengths and image distances fit within 0.02 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
