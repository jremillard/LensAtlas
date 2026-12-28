# Wide-angle lens, 6 elements, 1.926 mm, f/2

- lens: US9897782B1/embodiment-3
- source: US9897782B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.926
- f_number: 2
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.926 mm at
f/2, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.512 | 0.994 | 1.535 / 56 | element 1, asphere |
| 3 | 1.119 | 1.542 | air | asphere |
| 4 | 8.624 | 1.103 | 1.635 / 23.9 | element 2, asphere |
| 5 | -17.497 | 0.339 | air | asphere |
| 6 | infinity | 0.049 | air | stop |
| 7 | 2.211 | 0.756 | 1.535 / 56 | element 3, asphere |
| 8 | -1.958 | 0.06 | air | asphere |
| 9 | -12.887 | 0.495 | 1.635 / 23.9 | element 4, asphere |
| 10 | 1.685 | 0.099 | air | asphere |
| 11 | 3.057 | 1.203 | 1.535 / 56 | element 5, asphere |
| 12 | -1.639 | 0.258 | air | asphere |
| 13 | 7.299 | 0.812 | 1.635 / 23.9 | element 6, asphere |
| 14 | 1.737 | 0.84 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.9163 | 2.4159E-03 | 2.3993E-04 | 9.9379E-06 | 2.2699E-07 |
| 3 | -0.77953 | 7.0235E-03 | 4.6891E-03 | 1.1259E-03 | 6.3104E-05 |
| 4 | -33.71 | -2.7294E-02 | -1.3828E-02 | 6.6798E-03 | -7.2415E-04 |
| 5 | 150.34 | -5.5356E-02 | 1.7119E-02 | 4.8262E-03 | -1.5059E-03 |
| 7 | -3.5854 | -4.0946E-03 | -1.7559E-03 | -1.5046E-02 | -4.4192E-02 |
| 8 | 1.5027 | 9.736E-02 | -1.1997E-01 | 3.6285E-02 | -1.5209E-02 |
| 9 | 103.86 | -1.0592E-01 | 8.5799E-02 | -1.6145E-01 | 9.7064E-02 |
| 10 | -9.1221 | 1.8016E-02 | 1.0094E-03 | 1.1309E-03 | 2.7044E-04 |
| 11 | -1.0687 | -6.6417E-03 | 1.3542E-02 | -4.3853E-03 | 1.211E-03 |
| 12 | -2.8101 | 1.7645E-02 | 2.9788E-03 | -8.6737E-03 | 4.0752E-03 |
| 13 | -181.93 | -4.6053E-02 | -1.5228E-02 | 2.925E-03 | -2.1968E-03 |
| 14 | -8.6632 | -4.0609E-02 | 4.2452E-03 | -1.1019E-03 | 9.2207E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.926 | mm | 0.0077 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.576 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.161 | mm | 0.0733 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.064 | mm | 0.0165 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.294 | mm | 0.0184 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.182 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.771 | mm | 0.0302 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 9.2489), `f_element4` (calculated -2.31615),
  `f_element6` (calculated -3.80547): patent's element focal lengths follow from an index of about
  1.641, not the printed d-line 1.635 (~1% off).
