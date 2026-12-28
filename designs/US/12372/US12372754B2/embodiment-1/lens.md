# Wide-angle lens, 6 elements, 0.55 mm, f/2.25

- lens: US12372754B2/embodiment-1
- source: US12372754B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.55
- f_number: 2.25
- half_field_deg: 103.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and a photographing module". It has 6
elements and 10 aspheric surfaces. The focal length is 0.55 mm at f/2.25, with a half field of 103.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.864 | 0.596 | 1.804 / 46.5 | element 1 |
| 2 | 1.055 | 1.031 | air |  |
| 3 | -2.822 | 0.301 | 1.544 / 56 | element 2, asphere |
| 4 | 4.371 | 0.194 | air | asphere |
| 5 | -4.11 | 0.553 | 1.661 / 20.4 | element 3, asphere |
| 6 | -1.278 | 0.426 | air | asphere |
| 7 | infinity | 0.002 | air | stop |
| 8 | 0.991 | 0.483 | 1.544 / 56 | element 4, asphere |
| 9 | -0.717 | 0.083 | air | asphere |
| 10 | -0.37 | 0.245 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.044 | 0.033 | air | asphere |
| 12 | 0.84 | 0.445 | 1.544 / 56 | element 6, asphere |
| 13 | 6.227 | 0.389 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.5546 | -3.65E-02 | -3.0788E-03 | 5.2414E-04 | -8.8869E-03 | -1.5042E-04 | 0 | 0 |
| 4 | -9.4965 | -6.4188E-03 | -3.2724E-03 | -1.3766E-01 | 3.1552E-02 | -1.4494E-04 | 0 | 0 |
| 5 | 4.9217 | 8.7901E-02 | -1.1158E-01 | 5.4672E-02 | 5.4672E-02 | 1.6568E-01 | 3.1501E-02 | -3.6645E-01 |
| 6 | -8.4301 | -2.18E-01 | 3.1888E-01 | -1.7723E-01 | 1.7963E-01 | 1.2743E-01 | 2.5264E-01 | -6.5487E-01 |
| 8 | -33.224 | 3.6129E+00 | -4.0974E+01 | 3.0826E+02 | -1.5031E+03 | 2.6945E+03 | -1.3776E+04 | 1.7618E+04 |
| 9 | -7.2118 | -4.054E+00 | 1.6932E+01 | -9.0792E+01 | 1.8355E+02 | -1.1482E+02 | -1.19E+03 | 2.923E+03 |
| 10 | -4.1148 | -5.0678E+00 | 5.7842E+01 | -3.5108E+02 | 8.5863E+02 | -1.7244E+02 | 1.068E+02 | 1.4001E+03 |
| 11 | -6.2746 | 1.0163E+00 | 6.4101E+00 | -2.5724E+01 | 2.7314E+01 | 2.0168E+01 | 2.3754E+02 | -2.0027E+02 |
| 12 | -3.1108 | -4.3853E-01 | 3.2906E+00 | -1.1381E+01 | 1.9198E+01 | -5.3601E+00 | -3.3342E+01 | 4.2216E+01 |
| 13 | -96.476 | 2.8679E-01 | -8.3672E-01 | 2.7184E+00 | -2.3493E+00 | -7.9629E+00 | 8.7772E+00 | 7.3375E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.55 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.85 | mm | 0.0068 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.01 | mm | 0.00808 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 2.60362): printed 2.58 vs 2.604 at the listed index
  1.661 (patent likely used a 555 nm index).
