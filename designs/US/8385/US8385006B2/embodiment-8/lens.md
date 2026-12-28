# Miniature camera lens, 6 elements, 4.63 mm, f/2.6

- lens: US8385006B2/embodiment-8
- source: US8385006B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 2.6
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.63 mm at f/2.6, with a
half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.41342 | 0.712 | 1.517 / 64.2 | element 1, asphere |
| 3 | -5.5213 | 0.123 | air | asphere |
| 4 | -6.7051 | 0.3 | 1.583 / 30.2 | element 2, asphere |
| 5 | 72.0676 | 0.372 | air | asphere |
| 6 | -19.2308 | 0.3 | 1.614 / 25.6 | element 3, asphere |
| 7 | 15.1902 | 0.735 | air | asphere |
| 8 | -3.1777 | 0.649 | 1.53 / 55.8 | element 4, asphere |
| 9 | -2.79284 | 0.07 | air | asphere |
| 10 | 1.76154 | 0.669 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.21862 | 0.15 | air | asphere |
| 12 | 2.76652 | 0.42 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.56114 | 0.7 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.653053 | -5.08112E-03 | -6.4971E-03 | -8.77555E-03 | -3.55531E-03 | 0 | 0 |
| 3 | -17.4924 | -2.16452E-02 | -2.96536E-02 | -5.28819E-03 | 3.31555E-03 | 0 | 0 |
| 4 | -28.2346 | -5.92365E-03 | -2.6258E-02 | -8.95736E-03 | 1.89195E-02 | -5.02605E-03 | 0 |
| 5 | -77 | -5.6881E-04 | -5.40988E-03 | -1.1638E-03 | -3.62862E-03 | 0 | 0 |
| 6 | -2.26614 | -3.90888E-03 | 6.08392E-03 | 6.46792E-04 | -2.87004E-03 | 0 | 0 |
| 7 | -2.095 | 2.90111E-02 | -3.70138E-02 | 3.70935E-02 | -1.79563E-02 | 3.82634E-03 | 0 |
| 8 | -52.7329 | 2.53046E-02 | -4.12241E-02 | 1.79116E-02 | -4.91104E-03 | 8.39015E-05 | 0 |
| 9 | 0.401796 | -1.48295E-02 | 1.96023E-02 | -3.93335E-03 | -3.37609E-04 | 1.69969E-04 | 0 |
| 10 | -11.1632 | -6.78877E-02 | 1.85545E-02 | -8.30713E-04 | -9.31168E-04 | 1.23587E-04 | 4.57693E-07 |
| 11 | -72.3176 | -1.6787E-02 | 5.1606E-03 | -1.85847E-03 | 1.43935E-04 | 5.73756E-07 | 0 |
| 12 | -159.273 | -1.74539E-02 | 1.80914E-03 | 4.36023E-05 | 8.57367E-06 | 2.13791E-07 | -3.75526E-07 |
| 13 | -4.85171 | -3.08432E-02 | 3.86432E-03 | -1.88848E-04 | -1.45262E-06 | 1.05762E-06 | -1.46229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.5 | mm | 0.084 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.77 | mm | 0.11 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.47 | mm | 0.22 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.71 | mm | 0.0857 | printed | TABLE-US-00022 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.51 | mm | 0.0601 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
