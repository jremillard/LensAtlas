# Miniature camera lens, 5 elements, 4.74 mm

- lens: US8913155B2/example-4
- source: US8913155B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 5 elements and 10
aspheric surfaces. The focal length is 4.74 mm.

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
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 2.37 | 0.54 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -10.791 | 0.1 | air | asphere |
| 4 | 5.783 | 0.32 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.834 | 0.27 | air | asphere |
| 6 | 4.208 | 0.41 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 26.084 | 0.75 | air | asphere |
| 8 | -2.058 | 0.61 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.099 | 0.37 | air | asphere |
| 10 | 6.917 | 0.62 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.34 | 0.75 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.133 | 3.74182E-03 | -5.38332E-03 | -1.74089E-03 | 0 | 0 |
| 3 | -104.892 | 7.62554E-03 | 3.09561E-02 | -4.55914E-02 | 1.86478E-02 | 0 |
| 4 | -44.64 | -3.2984E-02 | 1.41861E-01 | -1.36131E-01 | 4.51274E-02 | 0 |
| 5 | -8.078 | 1.27253E-02 | 8.92795E-02 | -8.14523E-02 | 2.29761E-02 | 0 |
| 6 | -50.577 | 1.0305E-02 | -3.04839E-02 | 3.93565E-02 | -1.141E-02 | 0 |
| 7 | 23.445 | -1.96826E-02 | 6.03505E-03 | -1.33385E-02 | 7.68778E-03 | 0 |
| 8 | -0.44 | -9.05605E-04 | 9.89771E-04 | 6.3607E-03 | -3.53082E-03 | -2.89391E-05 |
| 9 | -1.675 | 1.44462E-02 | -2.25241E-02 | 9.92328E-03 | 1.68107E-03 | -7.91075E-04 |
| 10 | -263.448 | -2.35713E-02 | 1.46792E-03 | 5.87665E-04 | -8.69496E-05 | 3.41047E-06 |
| 11 | -7.42 | -3.00602E-02 | 5.24587E-03 | -7.6671E-04 | 6.31754E-05 | -2.03611E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the patent prints this height with the tables.
- Aperture: the plots of the patent are labelled with this F-number.
