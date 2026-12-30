# Wide-angle lens with gradient glass, 11 elements, 24.48 mm, f/2.86

- lens: US8189265B2/example-4
- source: US8189265B2
- example: Numerical Example 4, table 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 2.86
- half_field_deg: 41.48
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from the patent "Optical element having refractive index distribution and
optical apparatus". It has 11 elements. In one of them the index changes from the middle to the rim.
Such a part corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index in the gradient: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not
  change along the axis. N1 and N2 are Nr2 and Nr4 of the patent.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.921 | 3.48 | 1.61800 / 63.3 | element 1 |
| 2 | 269.364 | 0.15 | air |  |
| 3 | 39.103 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 16.39 | 7.08 | air |  |
| 5 | 18.456 | 2.62 | 1.80809 / 22.8 | element 3 |
| 6 | 25.75 | 4.09 | air |  |
| 7 | 19.071 | 0.9 | 1.83481 / 42.7 | element 4 |
| 8 | 10.225 | 2.9 | air |  |
| 9 | 58.071 | 3.47 | 1.75520 / 27.5 | element 5 |
| 10 | -337.057 | 0.37 | air |  |
| 11 | 53.775 | 5.25 | 1.64769 / 33.8 | element 6 |
| 12 | 26.907 | 2.43 | air |  |
| 13 | infinity | 1.52 | air | stop |
| 14 | 40.64 | 4.72 | 1.77900 / 49.7 | element 7 |
| 15 | -17.532 | 2.93 | air |  |
| 16 | -19.182 | 3.27 | 1.84887 / 23.9 | element 8 |
| 17 | 41.402 | 1.09 | gradient |  |
| 18 | 44.682 | 1.32 | air |  |
| 19 | -68.757 | 2.62 | 1.62041 / 60.3 | element 10 |
| 20 | -18.094 | 0.15 | air |  |
| 21 | -279.033 | 2.64 | 1.68385 / 55.1 | element 11 |
| 22 | -29.37 | 38 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.70874 | -1.7410E-03 | -1.0435E-06 |
| 1 | 0.4358 | 1.75983 | -2.0780E-03 | -1.4874E-06 |
| 1 | 0.4861 | 1.73307 | -1.8933E-03 | -1.2332E-06 |
| 1 | 0.5461 | 1.71620 | -1.7858E-03 | -1.0974E-06 |
| 1 | 0.6563 | 1.70031 | -1.6922E-03 | -9.8649E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0367 | printed | Numerical Example 4, table 4 in text.md |
| bf | paraxial image distance |  | 38 | mm | 0.15 | printed | Numerical Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The patent prints an angle of 38.26 degrees. The half field here follows from the printed image
  height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
