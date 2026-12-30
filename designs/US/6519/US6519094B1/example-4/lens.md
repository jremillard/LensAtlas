# Zoom lens, 11 elements, 3.01 to 63.339 mm, f/1.658 to 2.815

- lens: US6519094B1/example-4
- source: US6519094B1
- example: Example 4, tables 10 to 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.01 to 63.339
- f_number: 1.658 to 2.815
- half_field_deg: 31.3115 to 1.6385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 3.01 to 63.339
mm at f/1.658 to 2.815, with a half field of 31.3115 to 1.6385 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.01 | 2000 | 1.658 | 31.3115 | 0.7 | 21.74 | 8.31 | 2.005 | 3.289806 |
| 2 | 25.7 | 2000 | 2.243 | 3.955 | 16.844 | 5.596 | 2.833 | 7.482 | 3.286677 |
| 3 | 63.339 | 2000 | 2.815 | 1.6385 | 20.271 | 2.17 | 6.224 | 4.091 | 3.274074 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.65 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 20.17 | 5 | 1.58913 / 61.2 | element 2 |
| 3 | -178.03 | 0.15 | air |  |
| 4 | 19.5 | 2.8 | 1.60311 / 60.7 | element 3 |
| 5 | 52.8 | d5 | air |  |
| 6 | 52.8 | 0.6 | 1.805 / 39.6 | element 4 |
| 7 | 4.06 | 2.62 | air |  |
| 8 | -10.74 | 0.8 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.3 | 2.1 | 1.80518 / 25.5 | element 6 |
| 10 | 59.61 | d10 | air |  |
| 11 | 8.92 | 2.2 | 1.60602 / 57.8 | element 7, asphere |
| 12 | 23.47 | 0.5 | air | asphere |
| 13 | 14.02 | 1.8 | 1.60602 / 57.8 | element 8 |
| 14 | -27.64 | 0.45 | air |  |
| 15 | 23.84 | 0.6 | 1.84666 / 23.9 | element 9 |
| 16 | 9.11 | d16 | air |  |
| 17 | 8.85 | 0.6 | 1.68893 / 31.2 | element 10 |
| 18 | 4.52 | 2.55 | 1.60602 / 57.8 | element 11 |
| 19 | -45.02 | d19 | air | asphere |
| 20 | infinity | 2.8 | 1.51633 / 64.1 | filters and cover as one block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -2.17323 | -3.00532E-06 | 1.80852E-05 | 0 | 0 |
| 11 | 0.34951 | -1.30368E-04 | 2.30684E-06 | 0 | 0 |
| 12 | 0 | 2.86442E-04 | 5.29233E-06 | 6.19535E-08 | -7.62238E-11 |
| 19 | -154.293 | -1.12885E-05 | 3.07635E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 4, tables 10 to 12, in text.md |
| f_2 | focal length | position 2 | 25.7 | mm | 0.103 | printed | Example 4, tables 10 to 12, in text.md |
| f_3 | focal length | position 3 | 63.339 | mm | 0.253 | printed | Example 4, tables 10 to 12, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- **Misprint corrected:** the table of the aspheric terms names surface 15, but the lens table marks
  surface 19 with a star and not surface 15. With the terms on surface 19 the rays meet the axis
  within 0.05 mm at the wide end, with them on 15 they miss it by 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
