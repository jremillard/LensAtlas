# Miniature camera lens, 6 elements, 5.24 mm

- lens: US10131278B2/example-5
- source: US10131278B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: not given
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera,
vehicle-mounted camera, sensing device, and vehicle-mounted sensing device". It has 6 elements and 8
aspheric surfaces. The focal length is 5.24 mm, with a half field of 33.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 33.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.071 | 1.83 | 1.51633 / 64.14 | element 1 |
| 2 | 2.684 | 0.79 | air |  |
| 3 | 7.116 | 1.61 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 5.688 | 0.26 | air | asphere |
| 5 | infinity | 0.69 | air | stop |
| 6 | 74.662 | 3 | 1.72916 / 54.68 | element 3 |
| 7 | -5.303 | 0.1 | air |  |
| 8 | 4.357 | 2.21 | 1.535 / 55.73 | element 4, asphere |
| 9 | -9.799 | 0.1 | air | asphere |
| 10 | -18.239 | 0.75 | 1.6379 / 23.2 | element 5, asphere |
| 11 | 4.183 | 1.46 | air | asphere |
| 12 | 3.388 | 2.19 | 1.535 / 55.73 | element 6, asphere |
| 13 | 5.256 | 0.42 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.075475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -20.777 | 2.87776E-03 | -3.75735E-04 | -1.87715E-04 | 6.67293E-05 | -7.45152E-06 | 0 |
| 4 | -1.6691 | -3.74455E-03 | 5.10275E-04 | -7.55947E-05 | -7.71063E-06 | 0 | 0 |
| 8 | 0 | -1.29427E-03 | -1.97818E-04 | 9.19561E-06 | -8.5949E-07 | 0 | 0 |
| 9 | 0 | -5.05092E-03 | 1.65957E-03 | -3.77316E-04 | 3.79689E-05 | -9.77998E-07 | -3.88749E-08 |
| 10 | 0 | 2.95209E-04 | 3.50586E-03 | -1.04212E-03 | 1.1817E-04 | -4.64641E-06 | 0 |
| 11 | -0.1777 | -1.27375E-03 | 4.69866E-03 | -9.60099E-04 | 6.45876E-05 | 0 | 0 |
| 12 | -4.4232 | 3.96826E-04 | 8.18354E-05 | 2.41344E-05 | -2.3396E-06 | 0 | 0 |
| 13 | 0 | -1.03884E-02 | 2.7723E-04 | 9.85697E-06 | 2.84958E-06 | -7.39971E-07 | 3.0279E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
