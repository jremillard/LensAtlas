# Camera lens, 5 elements, 13.466 mm, f/1.6

- lens: US10095006B2/embodiment-4
- source: US10095006B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.466
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 13.466 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.751 | air | stop |
| 2 | 5.380806149 | 1.388 | 1.565 / 58 | element 1, asphere |
| 3 | 6.656398443 | 0.645 | air | asphere |
| 4 | 5.595748755 | 1.928 | 1.565 / 58 | element 2, asphere |
| 5 | -75.17370925 | 0.104 | air | asphere |
| 6 | 8.231504704 | 1.386 | 1.661 / 20.4 | element 3, asphere |
| 7 | 3.162120699 | 3.658 | air | asphere |
| 8 | 29.90494337 | 2.163 | 1.607 / 26.6 | element 4, asphere |
| 9 | -7.658827876 | 0.802 | air | asphere |
| 10 | -12.2979467 | 0.867 | 1.565 / 54.5 | element 5, asphere |
| 11 | 13.61188357 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 1.758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.02162819 | -5.00794E-04 | -6.151657E-06 | -1.23202E-07 | -2.266114E-08 |
| 3 | -0.1554548 | -1.554061E-03 | -2.490223E-05 | 4.811365E-07 | 1.322054E-08 |
| 4 | 0.3695729 | -4.085276E-04 | -4.059631E-05 | 5.67392E-07 | 2.448731E-08 |
| 5 | 50 | 2.927118E-03 | -1.27289E-04 | 9.32607E-06 | -2.136797E-07 |
| 6 | -6.568906 | -3.021159E-03 | 1.470998E-04 | -1.687507E-06 | -8.395733E-08 |
| 7 | -0.2574262 | -8.889925E-03 | 5.421101E-04 | -3.604958E-05 | 1.04134E-06 |
| 8 | 5.755016 | -1.151574E-03 | -3.324056E-05 | -4.834292E-06 | -5.302946E-08 |
| 9 | -0.05186804 | 5.499917E-04 | -3.283574E-05 | -6.661406E-06 | 2.014446E-07 |
| 10 | 4.821064 | -3.91183E-03 | 2.89809E-04 | -1.763684E-05 | 4.412755E-07 |
| 11 | -50 | -3.651049E-03 | 5.083133E-05 | -2.342635E-06 | 2.804506E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4657 | mm | 0.0539 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 35.547 | mm | 0.284 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.269 | mm | 0.0742 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.646 | mm | 0.0692 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.2 | mm | 0.0816 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.261 | mm | 0.0901 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 20 deg | 5 | mm | 0.1 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, distance to the image.
- **Doubtful value** `f_element3` (calculated -8.7162): printed focal length is at the 555 nm
  reference wavelength; the table index 1.661 is a d-line value.
