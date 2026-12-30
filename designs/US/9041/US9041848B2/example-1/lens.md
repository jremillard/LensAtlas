# Projection lens, 20 elements, -6.9 mm, f/3

- lens: US9041848B2/example-1
- source: US9041848B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -6.9
- f_number: 3
- half_field_deg: 62.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system, and projection-type image
display apparatus and image pickup apparatus using the same". It has 20 elements with 4 aspheric
surfaces. The focal length is -6.9 mm at f/3, with a half field of 62.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 17.2 behind surface 28, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.814 | 3.92 | 1.82 / 42.7 | asphere |
| 2 | 13.659 | 4.35 | air | asphere |
| 3 | 16.654 | 3.61 | 1.772 / 49.5 |  |
| 4 | 8.111 | 5.77 | air |  |
| 5 | 1050.049 | 1 | 1.805 / 25.4 |  |
| 6 | 13.303 | 1.48 | air |  |
| 7 | 31.609 | 1.87 | 1.772 / 49.5 |  |
| 8 | -295.242 | 0.5 | air |  |
| 9 | 31.218 | 13.76 | 1.772 / 49.5 |  |
| 10 | -15.179 | 0.62 | air |  |
| 11 | 139.551 | 1.49 | 1.696 / 55.5 |  |
| 12 | -15.54 | 1.24 | 1.805 / 25.4 |  |
| 13 | 10.662 | 3.23 | 1.563 / 60.6 |  |
| 14 | -26.383 | 17.09 | air |  |
| 15 | 38.949 | 4.5 | 1.805 / 25.4 |  |
| 16 | -107.135 | 0.29 | air |  |
| 17 | 18.445 | 6.02 | 1.805 / 25.4 |  |
| 18 | 40.195 | 19.01 | air |  |
| 19 | -11.729 | 1.5 | 1.834 / 37.1 |  |
| 20 | -166.339 | 2.55 | air |  |
| 21 | -26.706 | 3.98 | 1.805 / 25.4 |  |
| 22 | -20.649 | 0.5 | air |  |
| 23 | -77.267 | 5 | 1.834 / 37.1 |  |
| 24 | -20.071 | 0.5 | air |  |
| 25 | 64.062 | 2.16 | 1.834 / 37.1 |  |
| 26 | 2887.146 | 0.5 | air |  |
| 27 | 25.054 | 2.97 | 1.805 / 25.4 |  |
| 28 | 46.969 | 20.16 | air |  |
| 29 | -13.25 | 2 | 1.487 / 70.2 |  |
| 30 | -10.532 | 1.87 | air |  |
| 31 | -10.068 | 2.26 | 1.805 / 25.4 |  |
| 32 | 25.857 | 6.75 | 1.651 / 58.5 |  |
| 33 | -27.304 | 1.27 | air |  |
| 34 | -213.988 | 5.78 | 1.487 / 70.2 |  |
| 35 | -29.328 | 0.5 | air |  |
| 36 | -625 | 10 | 1.755 / 51.1 | asphere |
| 37 | -22.19 | 2 | air | asphere |
| 38 | infinity | 30 | 1.516 / 64.1 | plane plate |
| 39 | infinity | 19 | 1.805 / 25.4 | plane plate |
| 40 | infinity | 3.081369 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.371E-05 | -2.364E-07 | 5.192E-10 | -3.71E-13 | -3.717E-16 | 9.1204E-19 |
| 2 | 0 | 1.631E-05 | 2.296E-07 | -5.662E-09 | 5.797E-12 | 1.637E-13 | -6.2823E-16 |
| 36 | 0 | -2.317E-05 | -4.911E-09 | 6.517E-11 | -1.291E-13 | -2.623E-16 | 7.3652E-19 |
| 37 | 0 | 1.296E-06 | -1.537E-08 | 8.563E-11 | -1.961E-13 | 2.242E-16 | -1.5633E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -6.9 | mm | 0.069 | printed | Numerical Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image circle has a diameter of 26.2. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The display distance is not printed; the paraxial image distance behind the last prism is used.
- The picture is sharp on the axis and up to half of the image height, but not at the edge. A
  misprint in the high terms of surface 1 is possible; none could be proven, so everything is kept
  as printed.
- Stop: the text does not give its place. It is put where a ray that leaves the display parallel to
  the axis crosses the axis; projectors with a prism in front of the display are usually built so.
- The table was read by an AI from the text of the patent and traced before it was taken.
