# Fast standard lens with gradient glass, 10 elements, 51.7 mm, f/1.39

- lens: US8189265B2/example-5
- source: US8189265B2
- example: Numerical Example 5, table 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.39
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: AI

## Description

A fast standard lens by Canon from the patent "Optical element having refractive index distribution
and optical apparatus". It has 10 elements. In two of them the index changes from the middle to the
rim. Such a part corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index in the gradient: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not
  change along the axis. N1 and N2 are Nr2 and Nr4 of the patent.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.72 | 4.13 | 1.77250 / 49.6 | element 1 |
| 2 | 391.032 | 0.15 | air |  |
| 3 | 31.721 | 6 | 1.85026 / 32.3 | element 2 |
| 4 | 48.687 | 1.12 | air |  |
| 5 | 67.751 | 2.5 | 1.76182 / 26.5 | element 3 |
| 6 | 22.218 | 7.07 | air |  |
| 7 | infinity | 0.42 | gradient 1 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | infinity | 5.93 | air | stop |
| 10 | infinity | 1.64 | gradient 2 |  |
| 11 | infinity | 4.21 | air |  |
| 12 | -26.1 | 1.2 | 1.78472 / 25.7 | element 6 |
| 13 | 74.157 | 7.07 | 1.88300 / 40.8 | element 7 |
| 14 | -31.171 | 1.23 | air |  |
| 15 | -25.794 | 1.2 | 1.67270 / 32.1 | element 8 |
| 16 | 76.542 | 7.5 | 1.88300 / 40.8 | element 9 |
| 17 | -40.999 | 1.6 | air |  |
| 18 | 218.52 | 5.18 | 1.77250 / 49.6 | element 10, asphere |
| 19 | -62.802 | 37.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -71.171 | -1.7154E-06 | 2.1331E-09 | -7.5966E-12 | 6.8613E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.61909 | -4.0924E-04 | -5.6351E-08 |
| 1 | 0.4358 | 1.65222 | -4.9341E-04 | -8.1634E-08 |
| 1 | 0.4861 | 1.63533 | -4.4706E-04 | -6.7083E-08 |
| 1 | 0.5461 | 1.62417 | -4.2032E-04 | -5.9389E-08 |
| 1 | 0.6563 | 1.61323 | -3.9720E-04 | -5.3152E-08 |
| 2 | 0.5876 | 1.70874 | -7.7379E-04 | -2.0612E-07 |
| 2 | 0.4358 | 1.75983 | -9.2358E-04 | -2.9380E-07 |
| 2 | 0.4861 | 1.73307 | -8.4148E-04 | -2.4359E-07 |
| 2 | 0.5461 | 1.71620 | -7.9369E-04 | -2.1677E-07 |
| 2 | 0.6563 | 1.70031 | -7.5211E-04 | -1.9486E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.0776 | printed | Numerical Example 5, table 5 in text.md |
| bf | paraxial image distance |  | 37.5 | mm | 0.15 | printed | Numerical Example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The patent prints an angle of 21.74 degrees. The half field here follows from the printed image
  height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
