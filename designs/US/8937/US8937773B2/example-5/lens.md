# Wide-angle lens, 11 elements, 1 mm, f/2.6

- lens: US8937773B2/example-5
- source: US8937773B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: 58.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Projection lens and projection display
apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.6, with a
half field of 58.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.441 | 0.7757 | 1.491 / 57.58 | element 1, asphere |
| 2 | -4.8551 | 1.3268 | air | asphere |
| 3 | 12.1084 | 0.3051 | 1.70154 / 41.24 | element 2 |
| 4 | 2.6236 | 1.4198 | air |  |
| 5 | -22.0583 | 0.2179 | 1.63854 / 55.38 | element 3 |
| 6 | 2.5952 | 2.3558 | air |  |
| 7 | 18.5908 | 0.2179 | 1.63854 / 55.38 | element 4 |
| 8 | 3.7451 | 0.9278 | 1.62004 / 36.26 | element 5 |
| 9 | -11.1601 | 0.1646 | air |  |
| 10 | 2.8442 | 1.3349 | 1.51742 / 52.43 | element 6 |
| 11 | -17.7385 | 1.2984 | air |  |
| 12 | -3.7812 | 0.1743 | 1.83481 / 42.73 | element 7 |
| 13 | 3.925 | 0.0405 | air |  |
| 14 | 2.028 | 0.8538 | 1.58313 / 59.46 | element 8, asphere |
| 15 | -3.3495 | 0.1222 | air | stop, asphere |
| 16 | 11.9311 | 0.5627 | 1.497 / 81.54 | element 9 |
| 17 | -1.6839 | 0.0291 | air |  |
| 18 | -2.405 | 0.1453 | 1.834 / 37.16 | element 10 |
| 19 | 3.2735 | 0.7133 | 1.497 / 81.54 | element 11 |
| 20 | -1.9744 | 2.8609 | air |  |
| 21 | infinity | 0.1525 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 7.1321304E-02 | 1.8140593E-02 | -1.3147468E-02 | 2.175255E-03 | 8.116849E-05 | -2.8798139E-05 | -5.4268586E-06 |
| 2 | -1 | 7.6068846E-02 | -1.3803933E-03 | -3.4702252E-04 | -4.3248893E-04 | -5.233324E-05 | 1.0248983E-05 | 3.6093829E-06 |
| 14 | -0.29756785 | 0 | -7.0437671E-03 | 0 | -8.8449961E-03 | 0 | 1.2311124E-01 | 0 |
| 15 | -2.8201517 | 0 | 5.8478488E-02 | 0 | 1.0772767E-02 | 0 | -1.9305377E-02 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.514541E-08 | 1.4343865E-07 | 2.2322755E-08 | 4.7702575E-09 | -2.6524152E-09 | 2.9538462E-10 | -4.2987997E-11 |
| 2 | 1.0013731E-06 | -7.8314341E-08 | -1.4918061E-08 | -6.196902E-09 | 3.6199429E-10 | -1.4834477E-09 | 1.7882098E-10 |
| 14 | -2.7055496E-01 | 0 | 2.2131035E-01 | 0 | 1.398177E-02 | 0 | -8.2294199E-02 |
| 15 | 3.591392E-01 | 0 | -9.8338222E-01 | 0 | 1.1313234E+00 | 0 | -4.8463311E-01 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 7.8571347E-13 | 3.4514891E-13 | 2.4449731E-13 | -3.3445492E-14 |
| 2 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 |
| 15 | 2.434004E-11 | 4.939994E-12 | 7.3225666E-13 | -3.5979861E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.112 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.7 deg | 1.656 | mm | 0.0331 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, stop.
- No stop is marked in the patent. Surface 15 is used because the printed reduction-side pupil
  distance (-5.416) puts the stop just (0.08 mm) in front of it; with the stop on surface 1 no
  off-axis rays pass. The image height is half the printed image circle diameter.
- **Doubtful value** `ih` (no ray gets through): the printed image height is 1.656 (half of Im.φ
  3.312); the chief ray traced with the printed aspheres is lost above about 50 degrees.
