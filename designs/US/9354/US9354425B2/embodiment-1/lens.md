# Wide-angle lens, 4 elements, 0.74 mm, f/2.85

- lens: US9354425B2/embodiment-1
- source: US9354425B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.74
- f_number: 2.85
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle image capturing lens
assembly, image capturing device and vehicle device". It has 4 elements and 8 aspheric surfaces. The
focal length is 0.74 mm at f/2.85, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.359 | 0.3 | 1.613 / 59 | element 1, asphere |
| 2 | 1.114 | 0.725 | air | asphere |
| 3 | -2.18 | 0.74 | 1.64 / 23.3 | element 2, asphere |
| 4 | -1.536 | 0.17 | air | asphere |
| 5 | infinity | 0.22 | air | stop |
| 6 | 1.198 | 0.847 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.645 | 0.111 | air | asphere |
| 8 | -0.337 | 0.471 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.446 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.0866 | -1.5939E-02 | 1.3334E-02 | -7.3368E-03 | 1.5827E-03 | 0 | 0 | 0 |
| 2 | 0.88882 | -3.0738E-01 | 1.3359E-01 | 7.8721E-01 | -1.5876E+00 | -3.2235E-01 | 3.2946E+00 | -3.0956E+00 |
| 3 | -2.1991 | -1.7926E-01 | 1.8236E+00 | -1.0315E+01 | 1.4305E+01 | 0 | 0 | 0 |
| 4 | -80.022 | -2.0696E+00 | 1.0438E+01 | -3.943E+01 | 4.5976E+01 | 0 | 0 | 0 |
| 6 | -2.005 | -3.9002E-01 | -1.3809E+01 | 3.2341E+02 | -5.2182E+03 | 4.6528E+04 | -2.0833E+05 | 3.6492E+05 |
| 7 | -0.62863 | -1.031E+00 | -2.1711E+00 | -3.3906E+01 | 4.8727E+02 | -2.157E+03 | 4.4202E+03 | -3.6676E+03 |
| 8 | -1.2355 | -7.911E-01 | 1.3846E+01 | -1.0165E+02 | 5.0853E+02 | -1.3587E+03 | 1.7294E+03 | -8.3694E+02 |
| 9 | -3.3466 | -2.2144E+00 | 1.4151E+01 | -3.0438E+01 | 2.7071E+01 | 1.3448E+01 | -5.6235E+01 | 3.9481E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.74 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.93 | mm | 0.00744 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14, A16 of surfaces 2, 3
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 3.21449): printed 3.18, the table's element gives
  3.214.
