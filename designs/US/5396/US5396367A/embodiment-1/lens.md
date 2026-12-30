# Zoom lens, 10 elements, 4.344 to 42.886 mm, f/1.854 to 2.626

- lens: US5396367A/embodiment-1
- source: US5396367A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.344 to 42.886
- f_number: 1.854 to 2.626
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens assembly". It has
10 elements and 3 aspheric surfaces. The focal length is 4.344 to 42.886 mm at f/1.854 to 2.626. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.344 | 1.854 | 0.8 | 13.25 | 4.792 | 2 | 3.645401 |
| 2 | 21.491 | 2.215 | 9.418 | 4.632 | 1.162 | 5.63 | 3.645631 |
| 3 | 42.886 | 2.626 | 12.161 | 1.89 | 4.792 | 2 | 3.643174 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.009 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 16.984 | 4.9 | 1.58913 / 61.2 | element 2 |
| 3 | -66.65 | 0.15 | air |  |
| 4 | 14.233 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 41.145 | d5 | air |  |
| 6 | 44.785 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 5.156 | 1.9 | air |  |
| 8 | -6.139 | 0.6 | 1.6779 / 55.5 | element 5 |
| 9 | 5.845 | 1.8 | 1.80518 / 25.4 | element 6 |
| 10 | 147.19 | d10 | air |  |
| 11 | 7.283 | 2.8 | 1.60311 / 60.7 | element 7, asphere |
| 12 | -20.099 | 0.82 | air |  |
| 13 | 36.025 | 0.7 | 1.80518 / 25.4 | element 8 |
| 14 | 10.417 | d14 | air | asphere |
| 15 | 8.208 | 0.7 | 1.80518 / 25.4 | element 9 |
| 16 | 5.69 | 3 | 1.51633 / 64.1 | element 10 |
| 17 | -15.764 | d17 | air | asphere |
| 18 | infinity | 4 | 1.51633 / 64.1 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.597319 | -1.8176E-04 | -7.5302E-06 | 2.56976E-07 | -6.52307E-09 |
| 14 | 0.342145 | 1.89782E-04 | -1.0176E-05 | 3.81949E-07 | -2.26979E-08 |
| 17 | -21.5688 | -2.35784E-04 | 3.68488E-05 | -1.84785E-06 | 6.62663E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.344 | mm | 0.0174 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 21.491 | mm | 0.086 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 42.886 | mm | 0.172 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the text leaves out the index and Abbe number of the lens between surfaces 4
  and 5. Taken as 1.60311 / 60.7, the glass of this lens in embodiments 3 to 6: with it all three
  printed focal lengths follow within 0.01 % and the image stays at one place.
- Misprint corrected: the aspheric term of the fourth power of surface 17 is -2.35784E-4, the patent
  text has -2.35784E-1. Only with this power of ten does the light from the axis meet in one point.
- The spaces are those of Table 3, for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
