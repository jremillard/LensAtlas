# Camera lens, 6 elements, 10.5 mm, f/2.88

- lens: US10257408B2/lens-table-11
- source: US10257408B2
- example: Lens table 11, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.88
- half_field_deg: 27.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus that determines focal
points of a plurality of optical systems, image pickup apparatus, image pickup system, lens
apparatus, control method, and non-transitory computer-readable storage medium". It has 6 elements
and 12 aspheric surfaces. The focal length is 10.5 mm at f/2.88, with a half field of 27.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.658 | 1.15 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 8.092 | 2.75 | air | asphere |
| 3 | 3.713 | 1.55 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -32.881 | 0.5 | air | asphere |
| 5 | 5.257 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 3.116 | 0.43 | air | asphere |
| 7 | infinity | 1.56 | air | stop |
| 8 | -5.288 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -4.931 | 0.59 | air | asphere |
| 10 | 5.092 | 1.65 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 5.827 | 1.37 | air | asphere |
| 12 | 11.995 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 7.874 | 3.44961 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -26.6383 | -2.18872E-03 | 6.31429E-05 |
| 2 | 2.08397 | -3.26063E-03 | 2.84905E-05 |
| 3 | 0.110583 | 2.75665E-04 | -1.47214E-05 |
| 4 | -67.4747 | 3.16266E-03 | -8.64586E-05 |
| 5 | -1.66566 | -3.71526E-03 | 1.34066E-04 |
| 6 | 0.541702 | -9.62595E-03 | 1.70734E-04 |
| 8 | 3.16668 | 4.62242E-03 | 1.8158E-04 |
| 9 | 1.69035 | 5.27071E-03 | 1.69765E-04 |
| 10 | 1.13673 | 3.2295E-06 | 2.93792E-05 |
| 11 | 2.99335 | -2.40678E-03 | 7.59485E-05 |
| 12 | -9.39873 | -2.70967E-03 | 5.48169E-05 |
| 13 | -8.61644 | -1.90799E-03 | 9.68595E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | lens table of Lens table 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.45 | mm | 0.0138 | printed | lens table of Lens table 11 in text.md |
| ih | image height of the chief ray, magnitude | 27.32 deg | 3.88 | mm | 0.0776 | printed | lens table of Lens table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 5.936). The
  patent means something else, or the number was misread.
