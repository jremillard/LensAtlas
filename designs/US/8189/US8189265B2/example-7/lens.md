# Telephoto lens with gradient glass, 15 elements, 293.99 mm, f/4.14

- lens: US8189265B2/example-7
- source: US8189265B2
- example: Numerical Example 7, table 7, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 293.99
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from the patent "Optical element having refractive index distribution and
optical apparatus". It has 15 elements. In one of them the index changes from the middle to the rim.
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
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.29 | gradient |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 186.219 | 9.35 | 1.51741 / 57.7 | element 2 |
| 4 | -157.573 | 0.15 | air |  |
| 5 | 120.851 | 6.18 | 1.57071 / 45.0 | element 3 |
| 6 | 1149.692 | 3.49 | air |  |
| 7 | -192.596 | 3.4 | 1.84441 / 26.1 | element 4 |
| 8 | 278.314 | 19.83 | air |  |
| 9 | 72.73 | 9.42 | 1.51105 / 57.7 | element 5 |
| 10 | 1636.856 | 11.26 | air |  |
| 11 | 66.222 | 3 | 1.62917 / 34.2 | element 6 |
| 12 | 45.425 | 9.24 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | infinity | 4 | air |  |
| 15 | 190.555 | 3.75 | 1.75168 / 26.6 | element 7 |
| 16 | -117.898 | 2 | 1.88500 / 41.0 | element 8 |
| 17 | 81.708 | 27.22 | air |  |
| 18 | 151.123 | 1.6 | 1.67146 / 30.8 | element 9 |
| 19 | 29.394 | 8.4 | 1.64104 / 51.6 | element 10 |
| 20 | -75.901 | 2.75 | air |  |
| 21 | 53.249 | 5.11 | 1.87569 / 34.4 | element 11 |
| 22 | -52.435 | 1.5 | 1.83912 / 35.3 | element 12 |
| 23 | 30.701 | 4.88 | air |  |
| 24 | -41.375 | 1.5 | 1.71249 / 53.3 | element 13 |
| 25 | 1198.107 | 4.03 | air |  |
| 26 | 81.507 | 7 | 1.65694 / 31.9 | element 14 |
| 27 | -28.732 | 4 | 1.85997 / 42.7 | element 15 |
| 28 | -78.725 | 85.49 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65844 | -1.0798E-04 | -3.9922E-09 |
| 1 | 0.4358 | 1.69859 | -1.2979E-04 | -5.7733E-09 |
| 1 | 0.4861 | 1.67764 | -1.1784E-04 | -4.7534E-09 |
| 1 | 0.5461 | 1.66436 | -1.1088E-04 | -4.2084E-09 |
| 1 | 0.6563 | 1.65165 | -1.0483E-04 | -3.7648E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.99 | mm | 0.441 | printed | Numerical Example 7, table 7 in text.md |
| bf | paraxial image distance |  | 85.49 | mm | 0.15 | printed | Numerical Example 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The patent prints an angle of 3.64 degrees. The half field here follows from the printed image
  height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
