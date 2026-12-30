# Telephoto lens with gradient glass, 15 elements, 294 mm, f/4.06

- lens: US8189265B2/example-1
- source: US8189265B2
- example: Numerical Example 1, table 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.06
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
- Image plane: the last thickness is calculated, see the notes.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.64 | gradient |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 179.203 | 9.58 | 1.48749 / 70.2 | element 2 |
| 4 | -152.401 | 0.18 | air |  |
| 5 | 121.218 | 6.02 | 1.57250 / 57.7 | element 3 |
| 6 | 821.892 | 3.7 | air |  |
| 7 | -193.28 | 3.4 | 1.88300 / 40.8 | element 4 |
| 8 | 597.468 | 18.01 | air |  |
| 9 | 77.656 | 7.5 | 1.48749 / 70.2 | element 5 |
| 10 | 15272.385 | 9.94 | air |  |
| 11 | 64.136 | 3.89 | 1.75520 / 27.5 | element 6 |
| 12 | 48.246 | 10.84 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | infinity | 4 | air |  |
| 15 | 436.492 | 4 | 1.80518 / 25.4 | element 7 |
| 16 | -78.435 | 2 | 1.88300 / 40.8 | element 8 |
| 17 | 81.708 | 20.94 | air |  |
| 18 | 176.844 | 1.6 | 1.68893 / 31.1 | element 9 |
| 19 | 29.305 | 8.4 | 1.65160 / 58.5 | element 10 |
| 20 | -76.744 | 2.35 | air |  |
| 21 | 39.723 | 7.01 | 1.85026 / 32.3 | element 11 |
| 22 | -47.52 | 1.5 | 1.83481 / 42.7 | element 12 |
| 23 | 26.468 | 4.55 | air |  |
| 24 | -51.428 | 1.5 | 1.75500 / 52.3 | element 13 |
| 25 | 109.994 | 5.51 | air |  |
| 26 | 63.08 | 7 | 1.54814 / 45.8 | element 14 |
| 27 | -31.278 | 4 | 1.88300 / 40.8 | element 15 |
| 28 | -54.605 | 90.75 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.52415 | 1.3327E-05 | -5.7378E-11 |
| 1 | 0.4358 | 1.53706 | 1.7900E-05 | -1.0212E-10 |
| 1 | 0.4861 | 1.53133 | 1.6206E-05 | -8.4178E-11 |
| 1 | 0.5461 | 1.52658 | 1.4459E-05 | -6.7344E-11 |
| 1 | 0.6563 | 1.52116 | 1.1386E-05 | -4.2056E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 0.441 | printed | Numerical Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The back focus is printed as 87.1 mm and the total length as 236.3 mm. With the printed table the
  focal length is right, but the lens is sharp 90.75 mm behind its last surface (blur 0.003 mm RMS
  on the axis at f/4.06). At 87.1 mm it is not. No single other value of the table repairs that, so
  90.75 mm is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
