# Telephoto lens, 14 elements, 145.66 mm, f/8.25

- lens: US12601898B2/example-4
- source: US12601898B2
- example: Example 4, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.66
- f_number: 8.25
- half_field_deg: 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and 2 aspheric surfaces. The focal length is 145.66 mm at f/8.25, with a half field
of 9.9 degrees.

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
- Half field: 9.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8206 | 1.4997 | 1.91082 / 35.25 | element 1 |
| 2 | 122.265 | 0.1003 | air |  |
| 3 | 19.8823 | 3.7466 | 1.497 / 81.54 | element 2 |
| 4 | 162.3934 | 1.3658 | air |  |
| 5 | -49.3926 | 1.5003 | 1.79637 / 47.2 | element 3 |
| 6 | 155.6484 | 2.046 | 1.56506 / 42.8 | element 4 |
| 7 | -39.5378 | 0.1002 | air |  |
| 8 | 40.0763 | 1.9664 | 1.91082 / 35.25 | element 5 |
| 9 | 13.2902 | 3.1124 | 1.497 / 81.54 | element 6 |
| 10 | 109.5285 | 1.4995 | air |  |
| 11 | infinity | 1.5001 | air | stop |
| 12 | 26.3386 | 4.9422 | 1.53325 / 54.58 | element 7 |
| 13 | 91.4493 | 1.0004 | 1.75791 / 52.21 | element 8 |
| 14 | 19.0967 | 11.1792 | air |  |
| 15 | 240.7391 | 1.9254 | 1.83768 / 29.52 | element 9 |
| 16 | -13.0409 | 1.5096 | 1.816 / 46.55 | element 10 |
| 17 | 26.5756 | 1.1175 | air |  |
| 18 | 26.0718 | 4.1994 | 1.59335 / 38.66 | element 11 |
| 19 | -12.9147 | 1.5003 | 1.62713 / 60.11 | element 12 |
| 20 | 35.9459 | 1.5005 | air |  |
| 21 | 51.6145 | 2.6935 | 1.62884 / 35.12 | element 13, asphere |
| 22 | -36.792 | 3.3236 | air | asphere |
| 23 | -22.0356 | 1.4004 | 1.94595 / 17.98 | element 14 |
| 24 | -70.9972 | 33.9835 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -4.4139451E-06 | 4.5096851E-07 | -5.470927E-09 | 2.6265152E-11 |
| 22 | 0 | -1.1469551E-05 | 3.5960617E-07 | -3.6595035E-09 | 1.6525355E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.66 | mm | 0.583 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.9 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
