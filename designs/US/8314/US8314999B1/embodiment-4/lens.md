# Miniature camera lens, 4 elements, 3.61 mm, f/2.6

- lens: US8314999B1/embodiment-4
- source: US8314999B1
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.6
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.61 mm at f/2.6, with a half field
of 31.6 degrees.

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
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.085 | air | stop |
| 2 | 1.56085 | 0.513 | 1.544 / 55.9 | element 1, asphere |
| 3 | 28.4191 | 0.08 | air | asphere |
| 4 | 9.6712 | 0.481 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.2148 | 0.794 | air | asphere |
| 6 | 3.1737 | 0.478 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.61079 | 0.197 | air | asphere |
| 8 | 1.11669 | 0.665 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.26775 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.9004 | 1.41028E-01 | -1.65254E-01 | 3.08541E-02 | -2.67153E-01 | 3.29279E-01 | 2.70187E-01 | -7.74465E-01 |
| 3 | -1 | -3.16333E-01 | 2.18718E-01 | -3.06591E-02 | -1.38777E-01 | 9.21151E-02 | 1.70624E-01 | -4.90971E-01 |
| 4 | -1 | -2.52174E-01 | 3.39679E-01 | -5.027E-02 | 1.99421E-01 | -1.74248E-01 | -3.2289E-01 | 2.26114E-01 |
| 5 | 1.33529 | -2.56802E-02 | 1.76501E-01 | -5.48387E-02 | 4.50207E-02 | 4.44982E-02 | 7.01662E-02 | -1.63805E-01 |
| 6 | 3.39999 | -7.09362E-02 | -4.52782E-02 | 4.0448E-02 | -2.92674E-02 | 0 | 0 | 0 |
| 7 | -16.7675 | -6.18803E-02 | 4.49273E-02 | -3.24982E-02 | 8.01995E-05 | 3.72155E-03 | -8.11925E-04 | 0 |
| 8 | -0.769257 | -5.96583E-01 | 5.01473E-01 | -3.40382E-01 | 1.24855E-01 | -1.99571E-02 | 7.41554E-04 | 0 |
| 9 | -1.2145 | -3.34871E-01 | 2.32705E-01 | -1.14976E-01 | 3.08459E-02 | -3.92909E-03 | 1.72329E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
