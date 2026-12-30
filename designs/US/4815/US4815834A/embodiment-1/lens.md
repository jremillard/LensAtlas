# Fast objective of great length, f = 87.51 mm, F/1.86, with glass blocks between its two groups

- lens: US4815834A/embodiment-1
- source: US4815834A
- example: First embodiment, Table I
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.86
- wavelength_um: 0.5876
- reading: AI

## Description

A fast long objective by Rodenstock for a device where the aperture must stand far in front of the
image. An achromatic doublet works at the front, four to five lenses at the rear, and thick glass
blocks fill the space between.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 99.97 | air | aperture, stop |
| 2 | 127.72 | 17.3 | 1.62 |  |
| 3 | -190.41 | 1.2 | air |  |
| 4 | -137.74 | 6 | 1.79 |  |
| 5 | -325.46 | 41 | air |  |
| 6 | infinity | 34 | 1.52 |  |
| 7 | infinity | 34 | 1.52 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 57.05 | 11 | 1.69 |  |
| 10 | 229.58 | 0.5 | air |  |
| 11 | 46.81 | 12 | 1.69 |  |
| 12 | 204.62 | 7.7 | 1.77 |  |
| 13 | 24.58 | 4 | air |  |
| 14 | 36.91 | 9.3 | 1.69 |  |
| 15 | -100 | 2.4 | air |  |
| 16 | -56.03 | 2.3 | 1.58 |  |
| 17 | 56.84 | 5.4 | air |  |
| 18 | infinity | 3.2 | 1.49 |  |
| 19 | infinity | 0.2 | air |  |
| 20 | infinity | 0.9 | 1.51 |  |
| 21 | infinity | 0.03 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.51 | mm | 1.75 | printed | below the table |
| length | distance from the aperture to the focal plane |  | 292.9 | mm | 1 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only. Beside them the patent gives inner glass numbers
  of Schott (such as 955 or 2009), for which no list is at hand. Therefore the focal length comes
  out as 88.67, 1.3 percent too long. Rounding of the indexes explains this.
- With the rounded indexes the light still meets in one point, about 0.5 mm behind the printed focal
  plane.
- The aperture is not a row of the table. Its distance is the printed overall length minus the sum
  of the table.
- The index of the lens R_13 to R_14 is printed as 1.7 in the table and as 1.79 in claim 17. The
  same glass number has 1.79 in Table II, so 1.79 is used.
- The row for the surface R_24, R_25 is a cemented face.
- The table was read by an AI from the text of the patent and traced before it was taken.
