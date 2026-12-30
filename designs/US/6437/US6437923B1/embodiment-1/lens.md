# Zoom lens for reflex cameras, 18 elements, 29.07 to 193 mm, f/3.69 to 5.82

- lens: US6437923B1/embodiment-1
- source: US6437923B1
- example: Table 1, in text.md
- type: zoom lens for reflex cameras
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.07 to 193
- f_number: 3.69 to 5.82
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reflex cameras by Tamron Co., Ltd. from the patent "High zoom ratio lens". It has 18
elements and 3 aspheric surfaces. The focal length is 29.07 to 193 mm at f/3.69 to 5.82. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d23 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 29.07 | 3.69 | 37.5 | 1.768 | 19.553 | 5.785 | 41.12442 |
| 2 | 74.76 | 5.03 | not given | 23.261 | 10.101 | 3.36 | 62.04248 |
| 3 | 193 | 5.82 | not given | 42.131 | 0.969 | 1.913 | 73.85027 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.53 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 61.3 | 1 | air |  |
| 3 | 61.62 | 6.5 | 1.6968 / 55.5 | element 2 |
| 4 | -426.53 | 0.2 | air |  |
| 5 | 48.45 | 3.8 | 1.7725 / 49.6 | element 3 |
| 6 | 99.01 | d6 | air |  |
| 7 | 67.95 | 0.2 | 1.5361 / 41.2 | element 4, asphere |
| 8 | 55.55 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 14.26 | 5.8 | air |  |
| 10 | -35.32 | 0.9 | 1.72 / 50.2 | element 6 |
| 11 | 58.73 | 0.1 | air |  |
| 12 | 30.04 | 3.8 | 1.84666 / 23.8 | element 7 |
| 13 | -36.56 | 0.7 | air |  |
| 14 | -23.34 | 0.8 | 1.83481 / 42.7 | element 8 |
| 15 | -643.51 | d15 | air |  |
| 16 | infinity | 0.9 | air | stop |
| 17 | 34.75 | 0.2 | 1.5361 / 41.2 | element 9, asphere |
| 18 | 34.75 | 2.6 | 1.79952 / 42.2 | element 10 |
| 19 | -2289.84 | 0.1 | air |  |
| 20 | 26.02 | 2.5 | 1.72 / 50.2 | element 11 |
| 21 | 157.33 | 1.4 | air |  |
| 22 | -38.27 | 0.8 | 1.84666 / 23.8 | element 12 |
| 23 | 173.64 | d23 | air |  |
| 24 | 23.69 | 4.3 | 1.51633 / 64.1 | element 13 |
| 25 | -59.67 | 0.2 | air |  |
| 26 | 58.16 | 0.8 | 1.8061 / 40.9 | element 14 |
| 27 | 17.46 | 0.7 | air |  |
| 28 | 24.79 | 3.8 | 1.51823 / 59 | element 15 |
| 29 | -36.01 | 0.2 | 1.5361 / 41.2 | element 16 |
| 30 | -36.01 | 0.2 | air | asphere |
| 31 | 152.16 | 5.8 | 1.53172 / 48.9 | element 17 |
| 32 | -10.2 | 0.8 | 1.7725 / 49.6 | element 18 |
| 33 | 513.23 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 1.8366 | 9.76517E-06 | 8.27233E-09 | 1.82191E-11 | 6.33815E-13 |
| 17 | -0.1979 | 3.72528E-06 | 3.39383E-08 | 1.6258E-11 | -1.73954E-12 |
| 30 | 1.3716 | 6.11041E-07 | 1.08319E-07 | 2.76656E-10 | 1.51768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.07 | mm | 0.116 | printed | Table 1, in text.md |
| f_2 | focal length | position 2 | 74.76 | mm | 0.299 | printed | Table 1, in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the index of the lens at surface 31 is printed 1.53610, with the Abbe
  number 48.9. 1.53610 is the resin of the aspheric layers (41.2). The glass with 48.9 has 1.53172,
  and with it all three focal lengths come out as printed; with 1.53610 they are 2 to 3 % too short.
- **Doubtful values:** the aspheric terms of surface 30. As printed, the rays far from the axis do
  not meet the focus (17 mm error near the rim at the far end). With minus signs at A6 and A10 the
  picture is much sharper, but the text does not prove it, so the numbers are as printed.
- The patent prints A10 of surface 17 as "-1.73954 x -10 12", read as -1.73954 x 10^-12.
- The field is from the text: "approximately 75 degrees" at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
