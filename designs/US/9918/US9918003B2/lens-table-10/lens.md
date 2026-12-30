# Miniature camera lens, 6 elements, 7.5 mm, f/2.88

- lens: US9918003B2/lens-table-10
- source: US9918003B2
- example: Lens table 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.88
- half_field_deg: 36.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm at f/2.88,
with a half field of 36.69 degrees.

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
- Half field: 36.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.153 | 1.15 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 6 | 2.75 | air | asphere |
| 3 | 27.183 | 1.55 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -4.038 | 0.5 | air | asphere |
| 5 | 5.849 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 3.626 | 0.43 | air | asphere |
| 7 | infinity | 1.56 | air | stop |
| 8 | -30.741 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -6.722 | 0.59 | air | asphere |
| 10 | 5.066 | 1.65 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 6.28 | 1.37 | air | asphere |
| 12 | 18.583 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 6.571 | 3.451168 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 90 | -8.39451E-04 | 2.35285E-05 |
| 2 | -5.34082 | 4.03329E-03 | -1.66191E-05 |
| 3 | 63.3715 | 2.67153E-03 | -1.61664E-04 |
| 4 | -5.22262 | -1.37728E-03 | 2.77794E-05 |
| 5 | -2.62749 | -9.55365E-03 | 2.40785E-04 |
| 6 | -5.84224 | -6.942E-03 | 1.86444E-04 |
| 8 | 90 | 8.35122E-03 | 1.58826E-04 |
| 9 | -10.3311 | 3.42515E-03 | 6.46597E-04 |
| 10 | -3.10477 | 3.57728E-03 | 1.57487E-04 |
| 11 | -3.74031 | -8.1847E-04 | 4.37137E-04 |
| 12 | -90 | -7.97372E-03 | 3.60044E-04 |
| 13 | -11.9739 | -3.83591E-03 | 4.1278E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | lens table of Lens table 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.45 | mm | 0.0138 | printed | lens table of Lens table 10 in text.md |
| ih | image height of the chief ray, magnitude | 36.69 deg | 3.88 | mm | 0.0776 | printed | lens table of Lens table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 7.62811). The
  patent means something else, or the number was misread.
