# Zoom lens, 13 elements, 28.97 to 82.138 mm, f/4 to 4.5

- lens: US4571031A/example-2
- source: US4571031A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 82.138
- f_number: 4 to 4.5
- half_field_deg: 36.8 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom objective". It has 13
elements and 1 aspheric surface. The focal length is 28.97 to 82.138 mm at f/4 to 4.5, with a half
field of 36.8 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 28.97 | 4 | 36.8 | 41.2 | 0.402 | 36.30974 |
| 2 | 55.508 | not given | not given | 11.328 | 6.76 | 48.99287 |
| 3 | 82.138 | 4.5 | 14.75 | 0.7 | 12.869 | 61.16993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.037 | 2.2 | 1.804 / 46.6 | element 1 |
| 2 | 23.922 | 6.29 | air |  |
| 3 | 80.529 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 80.529 | 0.96 | air |  |
| 5 | 163.489 | 1.7 | 1.804 / 46.6 | element 3 |
| 6 | 33.28 | 4.71 | air |  |
| 7 | 58.956 | 2.39 | 1.69895 / 30.1 | element 4 |
| 8 | 105.309 | 0.15 | air |  |
| 9 | 33.532 | 2.86 | 1.76182 / 26.6 | element 5 |
| 10 | 51.323 | d10 | air |  |
| 11 | 35.727 | 3.88 | 1.6968 / 55.5 | element 6 |
| 12 | 556.159 | 0.13 | air |  |
| 13 | 40.076 | 2.06 | 1.691 / 54.8 | element 7 |
| 14 | 58.376 | 0.13 | air |  |
| 15 | 21.262 | 3.86 | 1.691 / 54.8 | element 8 |
| 16 | 57.894 | 2.87 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 426.769 | 3.05 | 1.84666 / 23.9 | element 9 |
| 19 | 15.272 | 2.16 | air |  |
| 20 | 38.365 | 3.62 | 1.5927 / 35.3 | element 10 |
| 21 | -43.22 | d21 | air |  |
| 22 | -119.827 | 3.89 | 1.69895 / 30.1 | element 11 |
| 23 | -35.698 | 0.83 | 1.804 / 46.6 | element 12 |
| 24 | 70.246 | 0.41 | air |  |
| 25 | 60.762 | 2.1 | 1.50137 / 56.4 | element 13 |
| 26 | -81.185 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.095E-06 | -1.8006E-09 | 1.7859E-11 | -1.417E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 55.508 | mm | 0.222 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 82.138 | mm | 0.329 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the last aspheric term, A10, is printed with the power "33 10^-14"; it is
  taken as -1.417 x 10^-14.
- The table was read by an AI from the text of the patent and traced before it was taken.
