# Wide-angle lens, 6 elements, 2.18 mm, f/2.23

- lens: US12761451B2/embodiment-3
- source: US12761451B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.23
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.18 mm at f/2.23, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6778 | 0.379 | 1.544 / 56 | element 1, asphere |
| 2 | 0.8382 | 0.728 | air | asphere |
| 3 | infinity | -0.197 | air |  |
| 4 | 2.6187 | 0.534 | 1.669 / 19.5 | element 2, asphere |
| 5 | 7.5327 | 0.202 | air | asphere |
| 6 | infinity | 0.039 | air | stop |
| 7 | 10.0491 | 1.109 | 1.544 / 56 | element 3, asphere |
| 8 | -200 | 0.069 | air | asphere |
| 9 | infinity | -0.018 | air |  |
| 10 | 2.0806 | 0.83 | 1.544 / 56 | element 4, asphere |
| 11 | -2.3691 | 0.098 | air | asphere |
| 12 | -0.883 | 0.502 | 1.669 / 19.5 | element 5, asphere |
| 13 | -2.1697 | 0.03 | air | asphere |
| 14 | 1.3487 | 1.5 | 1.544 / 56 | element 6, asphere |
| 15 | 5.896 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.4 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.9026 | -5.1274957E-02 | 1.9958958E-02 | -2.9935464E-03 | 2.3024239E-04 | 0 | 0 | 0 |
| 2 | -0.832939 | -9.7349459E-02 | -3.5309553E-02 | 2.4032659E-02 | -2.6983467E-02 | 2.7530998E-02 | 0 | 0 |
| 4 | 0.974786 | 5.9962397E-02 | 1.0592574E-01 | -3.1824286E-01 | 4.0885747E-01 | -2.073418E-01 | 0 | 0 |
| 5 | -88.0635 | 2.8027673E-01 | 4.6642227E-02 | -3.7218232E-01 | 1.8305993E+00 | -2.3359609E+00 | 0 | 0 |
| 7 | -1.99915 | 2.0956831E-01 | -6.1220354E-01 | 3.9197605E+00 | -1.2548909E+01 | 1.9292767E+01 | -1.1491233E+01 | 0 |
| 8 | 0 | -7.1597473E-01 | 1.9264827E+00 | -2.6556586E+00 | 1.8892126E+00 | -5.5421297E-01 | 1.3231917E-02 | 0 |
| 10 | -24.1048 | -4.9717121E-01 | 1.2598166E+00 | -1.5305818E+00 | 1.0221253E+00 | -3.560995E-01 | 5.450151E-02 | 0 |
| 11 | -6.67945 | -9.6092533E-02 | 2.3976598E-01 | -1.2509647E+00 | 2.3391989E+00 | -2.1704308E+00 | 1.0014379E+00 | -1.7840046E-01 |
| 12 | -0.836173 | 8.8137595E-01 | -1.1084022E+00 | 4.9246795E-01 | 6.397465E-01 | -1.1610704E+00 | 7.06168E-01 | -1.5386583E-01 |
| 13 | 0.228864 | 2.7733832E-01 | -2.0586172E-01 | 7.6096797E-02 | 1.135547E-02 | -2.735762E-02 | 1.3156901E-02 | -2.2267553E-03 |
| 14 | -1.01071 | -2.4812326E-01 | 1.9751975E-01 | -1.6113034E-01 | 8.8881028E-02 | -3.0570443E-02 | 5.976353E-03 | -5.023657E-04 |
| 15 | -90 | 3.3721108E-02 | -1.9273018E-02 | 2.6545705E-03 | 6.6123604E-04 | -3.2749537E-04 | 4.9393526E-05 | -2.6836821E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.42 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.62 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.64 | mm | 0.0211 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
