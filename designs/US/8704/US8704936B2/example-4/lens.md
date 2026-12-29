# Miniature camera lens, 4 elements, 3.54 mm

- lens: US8704936B2/example-4
- source: US8704936B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 4 elements and 8
aspheric surfaces. The focal length is 3.54 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.456 | 0.55 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -6.897 | 0.05 | air | asphere |
| 4 | -2258.8 | 0.28 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.235 | 0.53 | air | asphere |
| 6 | -2.578 | 0.55 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -1.151 | 0.43 | air | asphere |
| 8 | -2318.621 | 0.65 | 1.53463 / 56.22 | element 4, asphere |
| 9 | 1.718 | 0.37 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.139 | -2.03864E-02 | 1.54881E-01 | -5.45334E-01 | 7.84512E-01 | -3.81369E-01 | 7.9711E-02 | -2.49767E-01 |
| 3 | -103.695 | 3.16688E-01 | -9.40389E-01 | 7.40155E-01 | 1.04452E+00 | -1.00527E+00 | -6.19137E-01 | -8.83722E-01 |
| 4 | 9670017.87 | 4.12487E-01 | -1.02794E+00 | 2.67605E-01 | 2.26426E+00 | 1.43647E-01 | -6.50831E+00 | 3.81163E+00 |
| 5 | -0.584 | 1.72756E-01 | -1.58103E-01 | -4.02298E-01 | 1.16951E+00 | 5.44591E-01 | -2.96841E+00 | 1.59351E+00 |
| 6 | -8.186 | -5.41989E-02 | 2.49229E-02 | -1.01353E-01 | 1.10454E-01 | -2.8234E-02 | 0 | 0 |
| 7 | -4.093 | -1.8565E-01 | 2.15409E-01 | -2.61729E-01 | 1.90441E-01 | -4.56744E-02 | 0 | 0 |
| 8 | -9565019.263 | -8.28243E-02 | -5.75976E-03 | 2.093E-02 | -6.87118E-03 | 9.50462E-04 | -5.07049E-05 | 0 |
| 9 | -6.491 | -7.98649E-02 | 2.47472E-02 | -6.97247E-03 | 1.1197E-03 | -9.66188E-05 | 4.17267E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
