# Wide-angle lens, 9 elements, 5.95 mm, f/2.4

- lens: US12585087B2/example-3
- source: US12585087B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.95
- f_number: 2.4
- half_field_deg: 52.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 9 elements and 18 aspheric surfaces. The focal length is 5.95 mm at
f/2.4, with a half field of 52.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.939 | 0.6 | 1.5316 / 55.8 | element 1, asphere |
| 2 | -6.424 | 0.1 | air | asphere |
| 3 | -25.125 | 0.5 | 1.5316 / 55.8 | element 2, asphere |
| 4 | 5.29 | 0.43 | air | asphere |
| 5 | 2.267 | 0.51 | 1.5665 / 37.6 | element 3, asphere |
| 6 | 2.818 | 0.78 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 9.497 | 1.04 | 1.5316 / 55.8 | element 4, asphere |
| 9 | -8.508 | 0.1 | air | asphere |
| 10 | -21.08 | 1.13 | 1.5316 / 55.8 | element 5, asphere |
| 11 | -3.786 | 0.56 | air | asphere |
| 12 | -2.377 | 0.5 | 1.6707 / 19.3 | element 6, asphere |
| 13 | -4.105 | 0.23 | air | asphere |
| 14 | 4.056 | 0.73 | 1.5316 / 55.8 | element 7, asphere |
| 15 | 4.37 | 0.61 | air | asphere |
| 16 | -40.44 | 0.99 | 1.5316 / 55.8 | element 8, asphere |
| 17 | -2.574 | 0.18 | air | asphere |
| 18 | 6.294 | 1.1 | 1.5439 / 56 | element 9, asphere |
| 19 | 1.794 | 0.93 | air | asphere |
| 20 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 9.3099E-03 | -3.5824E-04 | 9.54582E-06 | 0 | 0 |
| 2 | 0 | 2.66359E-02 | -1.99812E-03 | 8.41741E-05 | 0 | 0 |
| 3 | 0 | 3.79372E-02 | -1.391E-03 | 7.73195E-05 | 0 | 0 |
| 4 | 0 | 8.30544E-03 | 7.72943E-03 | -1.08878E-03 | 0 | 0 |
| 5 | 0 | -2.54322E-02 | 8.6579E-03 | -2.23637E-03 | 0 | 0 |
| 6 | 0 | -8.83911E-04 | 6.29663E-03 | -5.82958E-04 | 0 | 0 |
| 8 | 0 | -4.91809E-04 | -1.28244E-03 | 7.44474E-04 | -3.78859E-04 | 0 |
| 9 | 0 | -2.1454E-02 | 5.52579E-04 | 6.02977E-04 | -2.37941E-04 | 0 |
| 10 | 0 | -2.05109E-02 | 1.13226E-03 | 0 | 0 | 0 |
| 11 | 0 | -1.67901E-02 | -1.60115E-05 | 0 | 0 | 0 |
| 12 | 0 | 6.79112E-03 | 3.43251E-03 | -1.30171E-04 | 0 | 0 |
| 13 | 0 | 6.45622E-04 | 2.61491E-03 | -1.91434E-04 | 0 | 0 |
| 14 | -1.00267 | -1.59819E-02 | 6.1822E-04 | -3.03179E-05 | 0 | 0 |
| 15 | 0 | -1.07829E-02 | -6.02261E-04 | 3.40396E-05 | 0 | 0 |
| 16 | 0 | 1.73588E-02 | -2.24424E-03 | 5.78829E-05 | 0 | 0 |
| 17 | -6.98573 | 2.38584E-02 | -2.67059E-03 | 1.18642E-04 | -2.10872E-06 | 0 |
| 18 | -10 | -3.85591E-03 | -9.68384E-04 | 1.09785E-04 | -4.38561E-06 | 6.22138E-08 |
| 19 | -5.64269 | -5.83331E-03 | 3.04762E-04 | -1.56297E-05 | 4.14627E-07 | -4.26432E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.95 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.39 | mm | 0.00956 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.98 deg | 7.89 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
