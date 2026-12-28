# Miniature camera lens, 3 elements, 3.42 mm, f/2.85

- lens: US9030761B2/embodiment-5
- source: US9030761B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.85
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.42 mm at f/2.85, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.091 | air | stop |
| 2 | 1.797 | 0.495 | 1.639 / 23.5 | element 1, asphere |
| 3 | 121.155 | 0.274 | air | asphere |
| 4 | -1.511 | 0.74 | 1.543 / 56.5 | element 2, asphere |
| 5 | -2.072 | 0.48 | air | asphere |
| 6 | 1.165 | 0.35 | 1.543 / 56.5 | element 3, asphere |
| 7 | 1.025 | 0.7 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0051 | 2.2596E-02 | 1.8621E-01 | -3.2833E-02 | -1.9254E-01 | -7.8767E-06 | -2.3377E-06 | -1.4925E-06 |
| 3 | 90 | 5.8859E-02 | 9.9507E-02 | 4.7745E-01 | -1.7538E-01 | -3.6786E-06 | -2.3466E-06 | -1.4948E-06 |
| 4 | -4.1473 | 9.383E-02 | 3.44E-01 | 1.4288E-01 | -2.6382E-01 | -4.387E-03 | -2.3206E-06 | -1.4681E-06 |
| 5 | -4.6998 | 6.2418E-03 | 1.6494E-01 | 7.5685E-02 | -7.5728E-02 | -3.8191E-02 | -9.3379E-03 | 4.767E-02 |
| 6 | -7.3134 | -7.1067E-02 | 1.976E-03 | 1.0315E-03 | 1.3099E-03 | -5.2365E-04 | -5.8428E-04 | 1.8564E-04 |
| 7 | -5.2678 | -8.0669E-02 | 1.8658E-02 | -3.9675E-03 | -8.1684E-04 | 1.7712E-04 | 1.3042E-04 | -4.4419E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.13 | mm | 0.153 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -136.81 | mm | 1.09 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -130.66): weak 3rd element (printed -136.81, calc
  -130.66), within the sensitivity to the 3-decimal radii.
