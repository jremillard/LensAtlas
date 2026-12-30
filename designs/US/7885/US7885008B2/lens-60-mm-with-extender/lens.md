# Cinema projection lens, 75 mm, with focal length extender

- lens: US7885008B2/lens-60-mm-with-extender
- source: US7885008B2
- example: Table 9 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for digital cinema with three display chips behind a long prism. With a pivoting
lens group that makes the focal length 1.25 times longer for the wide-screen format. By Jos.
Schneider Optische Werke GmbH, from the patent "Optical system for digital cinema projection".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.56 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260.116 | 6 | 1.6477 / 33.8 | element 1 |
| 2 | 83.104 | 13.18 | air |  |
| 3 | 279.392 | 6 | 1.497 / 81.5 | element 2 |
| 4 | 59.207 | 26.8 | air |  |
| 5 | -41.633 | 10 | 1.5168 / 64.2 | element 3 |
| 6 | -45.62 | 0.1 | air |  |
| 7 | 206.589 | 9.3 | 1.5584 / 54 | element 4 |
| 8 | -120.219 | 3.5 | air |  |
| 9 | 44.003 | 9.45 | 1.5688 / 56 | element 5 |
| 10 | 47.538 | 33.32 | air |  |
| 11 | 49.083 | 5.71 | 1.497 / 81.5 | element 6 |
| 12 | 30.177 | 7.12 | air | asphere |
| 13 | -447.776 | 1.9 | 1.62 / 36.3 | element 7, asphere |
| 14 | 62.709 | 1.08 | air |  |
| 15 | 50.447 | 9.9 | 1.603 / 65.5 | element 8 |
| 16 | -135.991 | 10.61 | air |  |
| 17 | 62.451 | 4.97 | 1.8467 / 23.8 | element 9 |
| 18 | 108.556 | 3.24 | 1.883 / 40.8 | cemented, element 10 |
| 19 | 86.779 | 5.63 | air |  |
| 20 | -163.039 | 2.41 | 1.883 / 40.8 | element 11 |
| 21 | 180.333 | 23.02 | air |  |
| 22 | -450.881 | 15.57 | 1.5924 / 68.3 | element 12 |
| 23 | -35.655 | 21.6 | 1.6134 / 44.3 | cemented, element 13 |
| 24 | -62.146 | 11.39 | air |  |
| 25 | -995.653 | 4.94 | 1.6134 / 44.5 | element 14 |
| 26 | 56.656 | 5 | air |  |
| 27 | 65.581 | 11.7 | 1.4388 / 95 | element 15 |
| 28 | -165.829 | 0.12 | air |  |
| 29 | 84.755 | 7.7 | 1.4388 / 95 | element 16 |
| 30 | -750.449 | 12 | air |  |
| 31 | infinity | 116.5 | 1.5168 / 62.2 | plane plate |
| 32 | infinity | 3 | 1.5085 / 61.2 | cemented |
| 33 | infinity | 4.0866 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 8.9E-08 | -1.7E-10 | -7E-14 |
| 13 | 0 | 6.1E-08 | -2E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 75 | mm | 0.38 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numbers of the surfaces in the patent: 2208, 2212, 2214, 2218, 2220, 2224, 2230, 2234, 2236, 2240,
  2242, 2246, 2248, 2252, 2254, 2258, 2262, 2266, 2270, 2272, 2276, 2278, 2282, 2286, 2288, 2292,
  2294, 2298, 22100, 22104, 22114, 22116, 22118.
- The focal length extender stands behind surface 12. It makes the focal length 1.25 times longer.
  75 mm is 1.25 times 60 mm; the headline of the table prints the focal length of the lens without
  it.
- The text says that the F-number becomes 1.25 times larger with the extender. The table prints 2.5.
- The aspheric terms of surface 12 are those of table 6, as the text says.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
