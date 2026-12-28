# Wide-angle lens, 6 elements, 1.85 mm, f/2

- lens: US10564398B2/table-3
- source: US10564398B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Rays Optics Inc. from the patent "Lens and manufacturing method thereof". It
has 6 elements and 8 aspheric surfaces. The focal length is 1.85 mm at f/2, with a half field of 70
degrees.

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
- Half field: 70 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2 | 1.3 | 1.54 / 56.1 | element 1, asphere |
| 2 | 1.4 | 2.7 | air | asphere |
| 3 | -4.6 | 0.5 | 1.54 / 56.1 | element 2, asphere |
| 4 | 55.7 | 0.1 | air | asphere |
| 5 | 8.3 | 2.4 | 1.66 / 20.4 | element 3, conic |
| 6 | -6 | 0.3 | air | conic |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.6 | 1.3 | 1.44 / 95.1 | element 4 |
| 9 | -2.8 | 0.1 | air |  |
| 10 | -9.3 | 0.5 | 1.66 / 20.4 | element 5, asphere |
| 11 | 3.3 | 0.2 | air | asphere |
| 12 | 3.6 | 2.2 | 1.54 / 56.1 | element 6, asphere |
| 13 | -3.2 | 0.9 | air | asphere |
| 14 | infinity | 0.2 | 1.52 / 64.1 |  |
| 15 | infinity | 2.7 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.1 |  |
| 17 | infinity | 0.1 | air |  |
| 18 | infinity | -0.179507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -37 | 1.6E-04 | 4.4E-06 | 5.4E-09 | 0 |
| 2 | -0.95 | -2.8E-03 | 2.5E-03 | -2.3E-04 | -1.4E-06 |
| 3 | -11 | -2.1E-02 | 5.9E-03 | -6E-04 | 2.2E-05 |
| 4 | 0 | -1.7E-02 | 1.2E-02 | -2E-03 | 2.8E-04 |
| 5 | -83 | 0 | 0 | 0 | 0 |
| 6 | -1.3 | 0 | 0 | 0 | 0 |
| 10 | 18 | -1.7E-02 | 3E-03 | -5.6E-04 | 0 |
| 11 | 0.17 | -3.8E-02 | 1E-02 | -1.8E-03 | 1.2E-04 |
| 12 | -0.3 | -2.8E-02 | 5.4E-03 | -6.4E-04 | 3E-05 |
| 13 | -0.75 | -5.8E-05 | -5.1E-04 | 3.3E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
- The table prints the image surface S18 at 0.1 behind the cover glass (interval 0.0), but with the
  two-digit data the paraxial focus is 0.18 short of it (and the stated TTL 16.1 is 0.1 less than
  the sum of the intervals), so the image is kept at the paraxial focus.
