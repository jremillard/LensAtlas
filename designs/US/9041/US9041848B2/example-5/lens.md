# Projection zoom lens, 17 elements, -12.5 to -13.9 mm, f/2 to 2.1

- lens: US9041848B2/example-5
- source: US9041848B2
- example: Example 5, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: -12.5 to -13.9
- f_number: 2 to 2.1
- half_field_deg: 37 to 34
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Imaging optical system, and projection-type image
display apparatus and image pickup apparatus using the same". It has 17 elements with 2 aspheric
surfaces. The focal length is -12.5 to -13.9 mm at f/2 to 2.1, with a half field of 37 to 34
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 27. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d34 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.5 | 2 | 37 | 2.24 | 1.63 | 5.84 | 0.5 | 6.032581 |
| 2 | -13.9 | 2.1 | 34 | 4.27 | 0.5 | 0.5 | 4.93 | 6.033686 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.731 | 2.38 | 1.677 / 54.8 | asphere |
| 2 | 6.147 | 5.37 | air | asphere |
| 3 | 16.57 | 5.21 | 1.799 / 29.8 |  |
| 4 | 130.697 | 1.42 | air |  |
| 5 | -39.422 | 6 | 1.612 / 37.0 |  |
| 6 | 11.401 | 5.65 | 1.772 / 49.5 |  |
| 7 | -28.798 | d7 | air |  |
| 8 | infinity | 1.47 | air |  |
| 9 | infinity | 4.47 | air |  |
| 10 | -9.175 | 1.86 | 1.698 / 30.1 |  |
| 11 | -236.127 | 1.49 | air |  |
| 12 | -28.694 | 4.52 | 1.772 / 49.5 |  |
| 13 | -11.784 | 0.5 | air |  |
| 14 | -150.946 | 4.33 | 1.772 / 49.5 |  |
| 15 | -23.677 | d15 | air |  |
| 16 | 44.02 | 4.01 | 1.696 / 55.5 |  |
| 17 | -154.312 | 12.6 | air |  |
| 18 | infinity | 15.55 | air |  |
| 19 | infinity | 8.78 | air |  |
| 20 | -12.964 | 6.3 | 1.805 / 25.4 |  |
| 21 | -20.184 | 0.5 | air |  |
| 22 | -79.437 | 6.31 | 1.772 / 49.5 |  |
| 23 | -26.803 | d23 | air |  |
| 24 | 25.089 | 5.79 | 1.733 / 51.4 |  |
| 25 | 94.021 | 11.28 | air |  |
| 26 | infinity | 11.15 | air |  |
| 27 | -17.106 | 4.02 | 1.805 / 25.4 |  |
| 28 | 39.895 | 1.07 | air |  |
| 29 | -51.285 | 6.3 | 1.799 / 29.8 |  |
| 30 | 23.544 | 7.78 | 1.487 / 70.2 |  |
| 31 | -10.252 | 1.6 | 1.761 / 26.5 |  |
| 32 | -16.281 | 3.53 | air |  |
| 33 | -576.999 | 5.72 | 1.595 / 67.7 |  |
| 34 | -21.736 | d34 | air |  |
| 35 | 33.403 | 2.85 | 1.808 / 22.7 |  |
| 36 | 73.744 | 3 | air |  |
| 37 | infinity | 31.74 | 1.516 / 64.1 | plane plate |
| 38 | infinity | 7.5 | 1.516 / 64.1 | plane plate |
| 39 | infinity | 19.5 | 1.805 / 25.4 | plane plate |
| 40 | infinity | d40 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.685 | -2.336E-05 | -1.96E-07 | 3.509E-09 | -2.113E-11 | 4.005E-14 |
| 2 | -0.7281 | -1.89E-04 | -4.63E-10 | -1.11E-09 | 7.618E-11 | -9.632E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -12.5 | mm | 0.125 | printed | Numerical Example 5 |
| f_2 | focal length | position 2 | -13.9 | mm | 0.139 | printed | Numerical Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image circle has a diameter of 18.8. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The display distance is not printed; the paraxial image distance behind the last prism is used.
- Stop: the text does not give its place. It is put where a ray that leaves the display parallel to
  the axis crosses the axis; projectors with a prism in front of the display are usually built so.
- The table was read by an AI from the text of the patent and traced before it was taken.
