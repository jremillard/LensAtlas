# Wide-angle lens, 6 elements, 3.17 mm, f/2.3

- lens: US9933598B2/example-6
- source: US9933598B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.3
- half_field_deg: 60.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 5 aspheric surfaces. The focal length is 3.17 mm at f/2.3, with a half field of
60.6 degrees.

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
- Half field: 60.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1872 | 1.02 | 1.58913 / 61.13 | element 1 |
| 2 | 3.646 | 1.9192 | air |  |
| 3 | -12.4211 | 0.75 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 12.9139 | 0.88 | air | asphere |
| 5 | -25.8772 | 3.5194 | 1.6968 / 55.53 | element 3 |
| 6 | -6.7127 | 1.3555 | air |  |
| 7 | infinity | 2.077 | air | stop |
| 8 | 5.4236 | 1.2 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -5.5486 | 0.2 | air | asphere |
| 10 | -44.6668 | 2 | 1.618 / 63.33 | element 5 |
| 11 | -3.8586 | 0.135 | air |  |
| 12 | -3.8051 | 1.0249 | 1.63367 / 23.82 | element 6, asphere |
| 13 | 26.9411 | 4.3139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.6272345 | -4.749095E-18 | 1.2163829E-02 | -1.601126E-03 | 1.7905137E-03 | -2.5409935E-03 | 3.9567205E-04 | 4.4087366E-04 |
| 4 | -5.9874885 | 4.1044057E-17 | 7.7210429E-03 | 1.650262E-02 | -9.2696127E-03 | -2.3931982E-03 | 2.3981602E-03 | 3.8239552E-04 |
| 8 | 3.0287923 | 5.1143821E-18 | 2.9152791E-03 | -4.6872939E-03 | -1.8909103E-03 | 3.9429397E-03 | 7.4943927E-04 | -2.1974492E-03 |
| 9 | -0.65035601 | 2.1161255E-18 | 1.2801563E-02 | -1.6295193E-02 | 7.4304502E-03 | 4.941424E-03 | -4.1333223E-03 | -6.5470413E-04 |
| 12 | -0.36045773 | 0 | -4.4264842E-03 | 2.7865906E-03 | 3.4698512E-04 | -2.1286148E-03 | 5.3457711E-04 | 4.1845964E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.2685794E-04 | -3.4587268E-05 | 1.2942369E-05 | 1.3427746E-06 | -6.0124814E-07 | -2.0544789E-08 | 1.0697457E-08 |
| 4 | -4.4131973E-04 | -2.8972009E-05 | 4.4046522E-05 | 9.2111854E-07 | -2.1814439E-06 | -1.1383709E-08 | 4.3015792E-08 |
| 8 | 2.4518216E-04 | 4.1199271E-04 | -6.8818386E-05 | -3.3546308E-05 | 3.6525729E-06 | 1.1024458E-06 | 5.4730703E-08 |
| 9 | 9.6499792E-04 | 4.3569995E-05 | -1.1841192E-04 | -1.2674655E-06 | 7.3392693E-06 | 6.682155E-09 | -1.8064244E-07 |
| 12 | -1.55595E-04 | -3.9683613E-05 | 1.5662362E-05 | 1.8699833E-06 | -6.6093491E-07 | -3.4278468E-08 | 9.8164513E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
