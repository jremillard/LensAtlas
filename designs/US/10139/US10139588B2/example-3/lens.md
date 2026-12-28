# Wide-angle lens, 10 elements, 5.165 mm, f/2.45

- lens: US10139588B2/example-3
- source: US10139588B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.165
- f_number: 2.45
- half_field_deg: 47.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 5.165 mm at f/2.45, with a half field
of 47.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.86482 | 2.008 | 1.85001 / 42.99 | element 1 |
| 2 | 10.2924 | 4.515 | air |  |
| 3 | 142.90293 | 2 | 1.61881 / 63.86 | element 2, asphere |
| 4 | 8.66311 | 2.904 | air | asphere |
| 5 | 35.02666 | 4.221 | 1.5611 / 43.53 | element 3 |
| 6 | -21.25122 | 1.006 | air |  |
| 7 | 39.09856 | 1 | 1.85 / 42.99 | element 4 |
| 8 | 9.16261 | 2.798 | air |  |
| 9 | 17.86446 | 8.599 | 1.64086 / 34.23 | element 5 |
| 10 | -18.20077 | 5.976 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 389.87494 | 3.027 | 1.51999 / 64.2 | element 6 |
| 13 | -16.18535 | 0.2 | air |  |
| 14 | -127.80455 | 6.463 | 1.819 / 25.89 | element 7 |
| 15 | 21.45568 | 0.509 | air |  |
| 16 | 17.45339 | 5.272 | 1.54023 / 63.48 | element 8 |
| 17 | -9.22667 | 1 | 1.85 / 22.5 | element 9 |
| 18 | -19.0416 | 0.2 | air |  |
| 19 | 26.10366 | 3.33 | 1.58313 / 59.44 | element 10, asphere |
| 20 | -26.75806 | 5 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 5.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.7755576E-18 | 1.4610664E-03 | -2.7723929E-04 | -1.365717E-05 | 2.7930283E-05 | -7.8794883E-06 | 7.151713E-08 |
| 4 | 0 | 3.0493186E-18 | 1.700577E-03 | -8.4748836E-04 | 3.3089179E-04 | -5.6010079E-05 | -1.2126538E-05 | 5.5159877E-06 |
| 19 | 0 | -8.6736174E-20 | -2.8963501E-05 | -4.3558855E-05 | 8.1274456E-06 | 2.355983E-06 | -1.0709141E-06 | 2.5194293E-08 |
| 20 | 0 | -1.7347235E-19 | 1.0690511E-05 | 2.3982877E-05 | -1.1463123E-05 | 1.3557914E-06 | 3.1515873E-07 | -5.1437222E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.2915481E-07 | -3.8846595E-08 | -5.067457E-09 | 1.1242084E-09 | 1.6837453E-11 | -1.4578646E-11 | 3.996889E-13 |
| 4 | -2.0579804E-07 | -1.7552362E-07 | 2.1498849E-08 | 2.3614635E-09 | -5.2896838E-10 | -4.166261E-12 | 5.7256864E-12 |
| 19 | 4.2080429E-08 | -3.9549062E-09 | -8.806926E-10 | 1.0758949E-10 | 1.1742108E-11 | -1.3849913E-12 | -1.0518411E-13 |
| 20 | -9.0035279E-09 | 6.7431504E-10 | 2.6707026E-10 | 8.018334E-13 | -5.8471114E-12 | -1.0837299E-13 | 7.7153016E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 9.2032503E-14 | -4.6011408E-15 | -2.2982974E-16 | 1.4772293E-17 |
| 4 | -2.0062331E-13 | -2.319821E-14 | 1.4072985E-15 | -5.1006908E-18 |
| 19 | 8.8404388E-15 | 5.7680959E-16 | -2.2492003E-17 | -1.4165565E-18 |
| 20 | 1.0119051E-15 | -5.3806179E-16 | -3.0270889E-18 | 1.5165496E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.165 | mm | 0.0207 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.9 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.7557): a real chief ray at the printed half angle lands at
  5.75 mm (example 5 reaches 5.5 at 19.2 deg), in all five examples; 2ω and Ymax do not agree in the
  patent.
