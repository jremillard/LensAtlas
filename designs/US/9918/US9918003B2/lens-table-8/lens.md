# Camera lens, 6 elements, 15 mm, f/2.88

- lens: US9918003B2/lens-table-8
- source: US9918003B2
- example: Lens table 8, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.88
- half_field_deg: 20.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 15 mm at f/2.88, with a
half field of 20.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.245 | 1.3 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 144.445 | 1.95 | air | asphere |
| 3 | 12.849 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -9.797 | 0.97 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | -13.239 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 7 | 60.932 | 0.2 | air | asphere |
| 8 | 5.788 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 4.534 | 1.35 | air | asphere |
| 10 | 5.805 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 4.659 | 1.28 | air | asphere |
| 12 | 5.752 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 6.534 | 4.54377 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -81.9456 | -5.31853E-04 | -7.42778E-06 |
| 2 | -90 | 9.14133E-05 | 1.43749E-05 |
| 3 | -10.8476 | 1.16459E-03 | -1.83197E-05 |
| 4 | 0.972251 | 1.35326E-04 | 7.8117E-06 |
| 6 | -63.9115 | 2.15637E-03 | 1.053E-05 |
| 7 | -90 | 4.80467E-03 | 7.24665E-05 |
| 8 | -10.2518 | 6.60769E-03 | 1.61089E-04 |
| 9 | 1.25753 | -2.95145E-05 | 3.76702E-04 |
| 10 | -1.25455 | -1.16553E-03 | 2.81324E-05 |
| 11 | -4.99122 | 1.63656E-03 | -1.60913E-04 |
| 12 | -0.581002 | -3.88415E-03 | 1.65437E-04 |
| 13 | 1.22656 | -4.86561E-03 | 1.16617E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | lens table of Lens table 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.55 | mm | 0.0182 | printed | lens table of Lens table 8 in text.md |
| ih | image height of the chief ray, magnitude | 20.26 deg | 3.88 | mm | 0.0776 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 5.51435). The
  patent means something else, or the number was misread.
