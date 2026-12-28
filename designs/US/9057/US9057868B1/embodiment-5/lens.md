# Wide-angle lens, 5 elements, 2.81 mm, f/2.2

- lens: US9057868B1/embodiment-5
- source: US9057868B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.2
- half_field_deg: 45.46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by GLORY SCIENCE CO., LTD. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.81 mm at f/2.2, with a half field of 45.46
degrees.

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
- Half field: 45.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.1 | 0.37 | 1.544 / 56.5 | element 1, asphere |
| 3 | 17.04 | 0.26 | air | asphere |
| 4 | 19.85 | 0.23 | 1.632 / 23 | element 2, asphere |
| 5 | 2.36 | 0.05 | air | asphere |
| 6 | 3.35 | 0.51 | 1.533 / 55.7 | element 3, asphere |
| 7 | -4.71 | 0.32 | air | asphere |
| 8 | -1.12 | 0.52 | 1.515 / 57 | element 4, asphere |
| 9 | -0.85 | 0.03 | air | asphere |
| 10 | 1.37 | 0.65 | 1.544 / 56.5 | element 5, asphere |
| 11 | 0.8 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.5534 | 4.7608E-02 | -1.2392E-01 | 3.8764E-01 | -1.8448E+00 | 3.3318E+00 | -2.5839E+00 | 0 |
| 3 | -20 | -1.045E-01 | -8.8631E-02 | -1.3688E-01 | -2.5284E-01 | 8.9725E-01 | -1.0927E+00 | 1.1739E-01 |
| 4 | 13.326 | -2.8628E-01 | 1.8467E-01 | -5.1955E-01 | -1.2056E-01 | 1.2696E+00 | -1.001E+00 | 6.5271E-02 |
| 5 | -15.972 | -1.9525E-01 | 3.3977E-01 | -4.2505E-01 | -6.4745E-03 | 1.2486E-01 | 2.9603E-01 | -2.5678E-01 |
| 6 | -34.064 | -1.1319E-01 | 1.6679E-01 | 1.035E-01 | -4.6394E-01 | 1.61391E-03 | 5.4659E-01 | -2.8293E-01 |
| 7 | 1.7279 | -1.1914E-01 | 1.0076E-01 | -3.0852E-01 | 7.4249E-01 | -4.9633E-01 | -1.1763E-01 | 1.4518E-01 |
| 8 | -6.7054 | -2.7536E-01 | -9.3345E-02 | 3.4991E-01 | 1.3595E-01 | -1.7851E-01 | -1.6991E-01 | 1.181E-01 |
| 9 | -2.4763 | -2.1468E-01 | 6.1533E-03 | 1.0066E-01 | 2.7339E-02 | -4.2783E-02 | 8.5913E-03 | 4.161E-04 |
| 10 | -0.83693 | -3.6183E-01 | 2.5142E-01 | -1.2567E-01 | 3.2047E-02 | -3.1683E-03 | 0 | 0 |
| 11 | -3.7821 | -8.9192E-02 | 4.3928E-02 | -1.4344E-02 | 2.2769E-03 | -1.4091E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.08 | mm | 0.0326 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.75 | mm | 0.046 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 4.13761): printed 4.08, calc 4.14; within/near the
  sensitivity of the steep element to the 2-decimal radii.
- **Doubtful value** `f_element5` (calculated -5.9085): printed -5.75, calc -5.91; within/near the
  sensitivity of the steep element to the 2-decimal radii.
