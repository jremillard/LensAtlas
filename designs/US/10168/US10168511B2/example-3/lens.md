# Wide-angle lens, 10 elements, 2.429 mm, f/2.3

- lens: US10168511B2/example-3
- source: US10168511B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.429
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.429 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.84997 | 1.014 | 1.755 / 52.32 | element 1 |
| 2 | 3.43528 | 0.908 | air |  |
| 3 | 56.33892 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 4.03326 | 2.704 | air | asphere |
| 5 | -10.61342 | 1.014 | 1.59282 / 68.62 | element 3 |
| 6 | 6.40959 | 0.18 | air |  |
| 7 | 7.92207 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -9.13862 | 2.268 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 7.81072 | 1.046 | 1.59201 / 67.02 | element 5, asphere |
| 11 | -5.87844 | 0.225 | air | asphere |
| 12 | -7.77341 | 0.563 | 1.804 / 46.58 | element 6 |
| 13 | 3.52966 | 2.166 | 1.497 / 81.54 | element 7 |
| 14 | -5.43673 | 0.225 | air |  |
| 15 | 5.5232 | 2.212 | 1.4971 / 81.56 | element 8, asphere |
| 16 | -3.6947 | 0.225 | air | asphere |
| 17 | -5.48766 | 0.563 | 1.804 / 46.58 | element 9 |
| 18 | 5.18911 | 2.383 | 1.497 / 81.54 | element 10 |
| 19 | -5.80642 | 3.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.5616021E-17 | 5.821827E-02 | -1.6795855E-02 | -4.4620314E-03 | 2.7138794E-03 | 2.1286316E-04 | -2.6147784E-04 |
| 4 | -6.1427089 | 1.6757237E-03 | 6.5993745E-02 | -1.3107042E-03 | -1.4966086E-02 | 2.9823671E-03 | 2.7436081E-03 | -1.1667856E-03 |
| 10 | 0 | 0 | -2.7378967E-03 | -8.2421224E-03 | 7.6416136E-03 | -3.4804569E-03 | -9.6284705E-04 | 2.0314291E-03 |
| 11 | 0 | 4.8800626E-17 | -5.7264647E-03 | -1.6312704E-04 | -6.0027742E-03 | 4.6198796E-03 | 3.5371263E-03 | -6.4904756E-03 |
| 15 | 0 | 4.7321421E-18 | -3.450302E-03 | 1.5410689E-03 | 6.8116826E-05 | -1.8641204E-03 | 1.4333424E-03 | -2.4307655E-04 |
| 16 | 0 | -4.7321421E-17 | 4.2042678E-03 | -1.5905808E-03 | 4.6891768E-03 | -5.10865E-03 | 1.9350401E-03 | 3.600294E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 3.9493957E-06 | 1.4209536E-05 | -1.7821525E-06 |
| 4 | -7.8135836E-05 | 1.0043735E-04 | -1.3417545E-05 |
| 10 | -2.0976277E-03 | 1.2216191E-03 | -2.9946897E-04 |
| 11 | 2.5242881E-03 | 3.6751063E-05 | -1.4938203E-04 |
| 15 | -1.5906911E-04 | 7.6879564E-05 | -9.8313359E-06 |
| 16 | -5.3611634E-04 | 1.6357494E-04 | -1.7067375E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.429 | mm | 0.00972 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
