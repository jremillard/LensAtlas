# Miniature camera lens, 5 elements, 5.905 mm, f/3.61

- lens: US8988793B2/example-3
- source: US8988793B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.905
- f_number: 3.61
- half_field_deg: 25.37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 5.905 mm at f/3.61, with a half field of 25.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.715 | 0.82 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | -9.433 | 0.058 | air | asphere |
| 3 | 8.995 | 0.448 | 1.6142 / 26 | element 2, asphere |
| 4 | 1.512 | 0.345 | air | asphere |
| 5 | 4.101 | 0.77 | 1.5346 / 56 | element 3, asphere |
| 6 | 5.06 | 0.557 | air | asphere |
| 7 | -5.909 | 0.453 | 1.6142 / 26 | element 4, asphere |
| 8 | -6.261 | 0.171 | air | asphere |
| 9 | 2.133 | 0.696 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.822 | 0.235 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.12 |  |
| 12 | infinity | 1.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.748E-03 | -6.028E-03 | 3.41E-02 | -2.208E-02 | 0 | 0 | 0 |
| 2 | 0 | 9.597E-02 | 1.868E-01 | -4.09E-01 | 2.008E-01 | 0 | 0 | 0 |
| 3 | 0 | 1.786E-02 | 3.03E-01 | -5.887E-01 | 2.732E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.254E-01 | 3.624E-01 | -4.699E-01 | 2.04E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.074E-01 | 1.674E-01 | -8.02E-02 | 1.429E-02 | 0 | 0 | 0 |
| 6 | 0 | -9.229E-02 | 1.3E-01 | -2.237E-01 | 2.431E-01 | -1.248E-01 | 2.626E-02 | -2.083E-04 |
| 7 | 0 | 1.722E-01 | -2.438E-01 | 1.486E-01 | -5.376E-02 | -8.934E-03 | 1.232E-02 | -1.89E-03 |
| 8 | 0 | -1.534E-02 | 3.45E-02 | -4.167E-02 | 1.454E-02 | -3.636E-03 | 1.329E-03 | -2.025E-04 |
| 9 | -15.41 | -3.113E-01 | 1.666E-01 | -4.358E-02 | 1.88E-03 | 8.446E-04 | 1.385E-04 | -4.609E-05 |
| 10 | -13.53 | -1.766E-01 | 8.321E-02 | -3.23E-02 | 9.143E-03 | -1.783E-03 | 2.034E-04 | -1.12E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.905 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
