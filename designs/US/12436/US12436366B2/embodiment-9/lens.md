# Camera lens, 5 elements, 13.89 mm, f/3.16

- lens: US12436366B2/embodiment-9
- source: US12436366B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.89
- f_number: 3.16
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 13.89 mm at f/3.16, with a half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6087 | 1.595 | 1.511 / 56.8 | element 1, asphere |
| 2 | -2.6449 | -0.409 | air | asphere |
| 3 | infinity | 0.556 | air | stop |
| 4 | -1.6287 | 0.654 | 1.587 / 28.3 | element 2, asphere |
| 5 | 14.8407 | 0.283 | air | asphere |
| 6 | 2.3753 | 0.732 | 1.68 / 18.2 | element 3, asphere |
| 7 | 3.6262 | 0.619 | air | asphere |
| 8 | infinity | 0.298 | air |  |
| 9 | 17.3553 | 0.34 | 1.614 / 25.6 | element 4, asphere |
| 10 | 11.4616 | 1.242 | air | asphere |
| 11 | -79.2513 | 0.35 | 1.534 / 56 | element 5, asphere |
| 12 | -51.2821 | -0.31 | air | asphere |
| 13 | infinity | 1.81 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 5.538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.133992 | -1.8945582E-03 | -5.9267933E-04 | 8.6798224E-04 | -5.0986524E-04 | 1.3986041E-04 | -1.8866886E-05 | 9.5602371E-07 |
| 2 | -7.837 | -5.7636818E-03 | 3.1034662E-02 | -2.6568059E-02 | 1.1103012E-02 | -2.5282495E-03 | 2.9928216E-04 | -1.4414183E-05 |
| 4 | -2.98075 | 9.0579744E-02 | -5.0749216E-02 | 1.7702522E-02 | -4.6477092E-03 | 1.164184E-03 | -2.5516647E-04 | 3.4519329E-05 |
| 5 | 40.984 | 9.0808835E-02 | -7.9583343E-02 | 3.9576227E-02 | -1.1951722E-02 | 2.1222439E-03 | -2.0326246E-04 | 7.9557525E-06 |
| 6 | -0.439365 | 1.169336E-02 | -2.500258E-02 | 1.4893869E-02 | -5.7533973E-03 | 1.5450208E-03 | -2.5494171E-04 | 1.7063556E-05 |
| 7 | 2.46682 | 7.9957216E-03 | -1.6821009E-02 | 8.4098988E-03 | -4.3368141E-03 | 1.8446488E-03 | -4.9030914E-04 | 4.689849E-05 |
| 9 | 41.2956 | -1.7885059E-02 | 8.4708151E-03 | -3.0311472E-03 | 5.6510379E-03 | -5.1830238E-03 | 2.3946643E-03 | -5.7769553E-04 |
| 10 | 40.5697 | -1.4045676E-02 | 8.5359446E-03 | 5.623803E-03 | -5.2616196E-03 | 2.4518668E-03 | -5.8178305E-04 | 4.3791715E-05 |
| 11 | -90 | -3.8507921E-02 | 7.9069082E-03 | -2.6809402E-03 | 1.0528398E-03 | -2.1301136E-04 | -8.230342E-06 | 1.5075278E-05 |
| 12 | -90 | -3.4689777E-02 | 4.3329373E-03 | -7.6275366E-05 | -8.9032569E-04 | 5.4610249E-04 | -1.6423912E-04 | 2.4893798E-05 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | -1.9426476E-06 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 9 | 5.4580193E-05 |
| 10 | 3.5701939E-07 |
| 11 | -1.9754724E-06 |
| 12 | -1.3946305E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.89 | mm | 0.0556 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.19 | mm | 0.0655 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -56.19 | mm | 0.45 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 270.79 | mm | 2.17 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
