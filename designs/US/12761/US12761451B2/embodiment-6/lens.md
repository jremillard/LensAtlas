# Wide-angle lens, 6 elements, 1.49 mm, f/1.9

- lens: US12761451B2/embodiment-6
- source: US12761451B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.49
- f_number: 1.9
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.49 mm at f/1.9, with a half field of 60 degrees.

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
| 1 | 6.3199 | 0.594 | 1.511 / 56.8 | element 1, asphere |
| 2 | 0.9814 | 0.935 | air | asphere |
| 3 | infinity | -0.244 | air |  |
| 4 | 2.4999 | 1.395 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.8298 | 0.077 | air | asphere |
| 6 | infinity | 0.087 | air | stop |
| 7 | 4.787 | 0.776 | 1.515 / 56.4 | element 3, asphere |
| 8 | 63.5432 | 0.084 | air | asphere |
| 9 | infinity | -0.005 | air |  |
| 10 | 2.0653 | 0.848 | 1.544 / 56 | element 4, asphere |
| 11 | -1.8507 | 0.171 | air | asphere |
| 12 | -0.7224 | 0.414 | 1.697 / 16.3 | element 5, asphere |
| 13 | -1.1972 | 0.03 | air | asphere |
| 14 | 1.1334 | 0.797 | 1.544 / 56 | element 6, asphere |
| 15 | 2.2074 | 0.45 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.29916 | -1.1362919E-02 | 3.9152612E-03 | -4.2715818E-04 | 2.0783468E-05 | 0 | 0 | 0 |
| 2 | -0.788764 | -7.1039999E-02 | 5.829403E-03 | -2.5435865E-02 | 2.0975046E-02 | -3.8553267E-03 | 0 | 0 |
| 4 | -11.6424 | 7.2534165E-02 | -8.4142564E-02 | 5.6977154E-02 | -1.6009831E-02 | 1.0796869E-03 | 0 | 0 |
| 5 | -55.3526 | 1.9766895E-01 | -9.6518569E-02 | 1.103853E+00 | -3.6650594E+00 | 4.8207896E+00 | 0 | 0 |
| 7 | -54.2939 | 1.9184989E-01 | -9.9729927E-02 | 8.1274282E-01 | -2.7979665E+00 | 4.3661663E+00 | -2.5262077E+00 | 0 |
| 8 | -90 | -5.802508E-01 | 1.4201468E+00 | -2.3965819E+00 | 2.9110951E+00 | -2.278681E+00 | 8.4859511E-01 | 0 |
| 10 | -38.0158 | -1.1919122E-01 | 5.7902626E-03 | 4.4314222E-01 | -6.7282183E-01 | 4.1902574E-01 | -9.8654841E-02 | 0 |
| 11 | -6.79396 | -3.2058223E-01 | 8.5425655E-01 | -1.8809795E+00 | 2.4736944E+00 | -1.8641347E+00 | 7.4630021E-01 | -1.2006349E-01 |
| 12 | -0.944801 | 8.1154119E-01 | -6.945171E-01 | 8.6997894E-02 | 6.0589242E-01 | -8.196111E-01 | 4.5289542E-01 | -9.2095144E-02 |
| 13 | -0.681571 | 3.812916E-01 | -2.8920302E-01 | 3.0269458E-01 | -2.8178475E-01 | 1.5193694E-01 | -4.0394314E-02 | 4.135167E-03 |
| 14 | -1.10397 | -2.1713706E-01 | 1.2785922E-01 | -6.4823048E-02 | 1.9533462E-02 | -3.2533591E-03 | 2.830564E-04 | -1.0176116E-05 |
| 15 | -1.9571 | -4.0252463E-02 | 1.509197E-02 | -1.1772422E-02 | 5.0906481E-03 | -1.1297834E-03 | 1.2219936E-04 | -5.1130955E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.25 | mm | 0.05 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10 | mm | 0.08 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
