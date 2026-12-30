# Wide-angle lens, 10 elements, 20.2 mm, f/1.85

- lens: US8867147B2/example-5
- source: US8867147B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.2
- f_number: 1.85
- half_field_deg: 48.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith and method for manufacturing imaging lens". It has 10 elements and 4 aspheric surfaces.
The focal length is 20.2 mm at f/1.85, with a half field of 48.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.4 | 2 | 1.6779 / 55.34 | element 1 |
| 2 | 14.7 | 8.8 | air | asphere |
| 3 | 40.93 | 1.5 | 1.741 / 52.64 | element 2 |
| 4 | 31.487 | 9.55 | air | asphere |
| 5 | -44.271 | 2 | 1.49782 / 82.52 | element 3, asphere |
| 6 | 34.432 | 15 | 1.8044 / 39.58 | element 4 |
| 7 | -144.886 | 12.46 | air |  |
| 8 | infinity | 6.42 | air | stop |
| 9 | 119.763 | 8.74 | 1.49782 / 82.52 | element 5 |
| 10 | -28.514 | 1 | 1.7728 / 49.45 | element 6 |
| 11 | -70.685 | 0.99 | air |  |
| 12 | 34.375 | 10.24 | 1.49782 / 82.52 | element 7 |
| 13 | -87.851 | 4.21 | air |  |
| 14 | 69.68 | 5.54 | 1.49782 / 82.52 | element 8 |
| 15 | -78.466 | 1.39 | 1.8061 / 40.92 | element 9 |
| 16 | 23.736 | 9.6 | 1.58913 / 61.13 | element 10 |
| 17 | -52.519 | 39.088257 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5241 | -1.10225E-05 | -2.84986E-09 | -8.83468E-11 | -3.30023E-14 |
| 4 | -1.2716 | 2.31803E-05 | 3.75925E-09 | 2.32637E-10 | -3.37989E-13 |
| 5 | -1.2538 | 3.04922E-07 | 3.27983E-09 | -2.2526E-11 | 2.77982E-14 |
| 17 | -10.7414 | 4.25887E-06 | 1.37568E-08 | 2.57088E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.2 | mm | 0.0808 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
