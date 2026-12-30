# Camera lens, 6 elements, 10.5 mm, f/2.88

- lens: US9918003B2/lens-table-7
- source: US9918003B2
- example: Lens table 7, in text.md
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

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 10.5 mm at f/2.88, with a
half field of 27.32 degrees.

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
- Half field: 27.32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15 | 1.3 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 17.96 | 1.95 | air | asphere |
| 3 | 6.796 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -7.146 | 0.97 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | -14.236 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 7 | -98.169 | 0.2 | air | asphere |
| 8 | 5.334 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 4.199 | 1.35 | air | asphere |
| 10 | 5.372 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 9.899 | 1.28 | air | asphere |
| 12 | 5.128 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 3.875 | 4.547645 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 8.00699 | -1.47327E-03 | 7.30169E-05 |
| 2 | -36.5224 | -5.44314E-04 | 5.29084E-05 |
| 3 | -3.2783 | 9.82143E-04 | 1.93818E-05 |
| 4 | -1.26439 | 1.25692E-03 | -7.42342E-06 |
| 6 | -5.37243 | 1.0093E-03 | 8.59265E-05 |
| 7 | -90 | 2.44487E-03 | 1.02366E-04 |
| 8 | -5.01056 | 8.62296E-03 | 6.49491E-05 |
| 9 | 0.61497 | 2.64291E-03 | 4.35217E-04 |
| 10 | 0.718277 | 3.35315E-03 | -1.54486E-04 |
| 11 | 1.51189 | 5.61145E-03 | -1.70734E-04 |
| 12 | 0.904194 | -6.62979E-03 | -1.5575E-04 |
| 13 | -0.00657254 | -9.21593E-03 | 2.82444E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | lens table of Lens table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.55 | mm | 0.0182 | printed | lens table of Lens table 7 in text.md |
| ih | image height of the chief ray, magnitude | 27.32 deg | 3.88 | mm | 0.0776 | printed | lens table of Lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 5.32373). The
  patent means something else, or the number was misread.
