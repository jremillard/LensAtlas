# Miniature camera lens, 3 elements, 3.71 mm, f/2.8

- lens: US7692874B2/example-5
- source: US7692874B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.8
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Wide-angle optical system and
imaging apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is
3.71 mm at f/2.8, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 3.324 | 1.01 | 1.53071 / 55.69 | element 1, asphere |
| 3 | -1.674 | 0.54 | air | asphere |
| 4 | -0.757 | 0.66 | 1.63493 / 23.9 | element 2, asphere |
| 5 | -1.327 | 0.3 | air | asphere |
| 6 | 3.358 | 1.5 | 1.53071 / 55.69 | element 3, asphere |
| 7 | 2.819 | 0.49 | air | asphere |
| 8 | infinity | 0.55 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.092 | -5.50591E-02 | -5.09238E-02 | -7.58536E-02 | 0 |
| 3 | -0.576 | -8.24414E-02 | -4.45512E-02 | 5.35929E-02 | -3.84535E-02 |
| 4 | -1.012 | 1.68277E-01 | 1.10237E-01 | -6.94271E-02 | 1.40257E-02 |
| 5 | -0.99 | 1.04031E-01 | 5.26561E-02 | -1.30418E-02 | 0 |
| 6 | -17.986 | 1.55583E-02 | -3.08028E-02 | 1.16072E-02 | -1.74421E-03 |
| 7 | -11.416 | 1.13495E-03 | -9.12222E-03 | 1.80868E-03 | -1.45708E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.15 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
