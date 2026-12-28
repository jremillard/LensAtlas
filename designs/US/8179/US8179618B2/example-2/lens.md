# Miniature camera lens, 5 elements, 3.69 mm, f/2.4

- lens: US8179618B2/example-2
- source: US8179618B2
- example: Example 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.4
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Optical unit and image pickup
apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 3.69 mm at f/2.4, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.806 | 0.6 | 1.531 / 56 | element 1, conic |
| 2 | -23.094 | 0.1 | air | asphere |
| 3 | 3.288 | 0.666 | 1.531 / 56 | element 2, asphere |
| 4 | 20.835 | 0.783 | air | stop, asphere |
| 5 | -1.292 | 0.6 | 1.632 / 23 | element 3, asphere |
| 6 | -2.278 | 0.1 | air | asphere |
| 7 | 3.353 | 2.227 | 1.531 / 56 | element 4, asphere |
| 8 | -1.19 | 0.68 | air | asphere |
| 9 | -1.102 | 0.6 | 1.632 / 23 | element 5, asphere |
| 10 | -1100 | 0.2 | air | asphere |
| 11 | infinity | 0.145 | 1.517 / 64.2 |  |
| 12 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.611 | 0 | 0 | 0 | 0 |
| 2 | -10 | -5.94E-03 | 1.26E-02 | -6.41E-03 | 1.07E-03 |
| 3 | -2.697 | -1.53E-04 | 1.35E-02 | -1.44E-03 | -6.06E-03 |
| 4 | 10 | -1.55E-02 | -4E-03 | -2.34E-03 | -1.24E-02 |
| 5 | -1.625 | 4.54E-02 | -5.03E-02 | -1.68E-02 | -1.14E-02 |
| 6 | -4.194 | 3.87E-02 | 3.74E-03 | -1.55E-02 | 3.13E-03 |
| 7 | -6.588 | -3.81E-04 | 5.57E-04 | -1.69E-04 | 1.96E-05 |
| 8 | -2.269 | -2E-02 | 1.49E-03 | 3.83E-04 | -3.02E-05 |
| 9 | -3.713 | 3.53E-02 | -2.57E-02 | 6.56E-03 | -6.54E-04 |
| 10 | -10 | 4.39E-02 | -1.9E-02 | 3.44E-03 | -2.55E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
- The diaphragm stands between the second and third lens; its position in that space is not printed,
  so the stop is placed at surface 4.
