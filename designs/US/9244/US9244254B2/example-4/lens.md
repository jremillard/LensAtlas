# Miniature camera lens, 3 elements, 2.53 mm, f/2.6

- lens: US9244254B2/example-4
- source: US9244254B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.6
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.53 mm at f/2.6, with a half field of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.03 | 0.411 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 1.943 | 0.271 | air | asphere |
| 3 | 34.804 | 0.25 | 1.5438 / 55.6 | element 2, asphere |
| 4 | -22.62 | 0.374 | air | asphere |
| 5 | 1.761 | 0.872 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.707 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.408E-02 | 7.889E-01 | -3.881E+00 | -1.795E+01 | 8.232E+01 | 3.127E+02 | -1.189E+03 |
| 2 | 0 | -1.966E-02 | 2.825E-01 | 3.307E+00 | -1.174E+01 | -2.719E+01 | 1.322E+02 | -8.942E+01 |
| 3 | 0 | -9.018E-01 | 4.135E+00 | -1.706E+01 | 3.533E+01 | -2.052E+01 | 1.076E+01 | -6.001E+01 |
| 4 | 0 | -1.068E+00 | 2.993E+00 | -7.375E+00 | 1.014E+01 | -2.235E+00 | 1.786E+00 | -4.567E+00 |
| 5 | 0 | -6.657E-01 | 3.202E-01 | -1.582E-01 | -2.109E-01 | 3.145E-01 | 2.067E-02 | -7.033E-02 |
| 6 | 0 | -2.519E-01 | 1.75E-02 | 3.163E-02 | -1.182E-02 | -7.73E-03 | 5.276E-03 | -8.944E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.25 | mm | 0.202 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.59 | mm | 0.181 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
