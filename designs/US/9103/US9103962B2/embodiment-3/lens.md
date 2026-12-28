# Wide-angle lens, 6 elements, 2.96 mm, f/2.08

- lens: US9103962B2/embodiment-3
- source: US9103962B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.08
- half_field_deg: 46.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.08, with a half field
of 46.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2739.97 | 0.873 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3 | 2.598 | air | asphere |
| 3 | -1.486 | 0.5 | 1.535 / 56.3 | element 2, asphere |
| 4 | -1.714 | -0.17 | air | asphere |
| 5 | infinity | 0.522 | air |  |
| 6 | 6.796 | 2.196 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.079 | -0.024 | air | asphere |
| 8 | infinity | 0.124 | air | stop |
| 9 | 10.801 | 2.89 | 1.62 / 60.3 | element 4 |
| 10 | -3.004 | 0.214 | air |  |
| 11 | -1.7 | 0.744 | 1.634 / 23.8 | element 5, asphere |
| 12 | -27.625 | 0.1 | air | asphere |
| 13 | 3.167 | 1.133 | 1.535 / 56.3 | element 6, asphere |
| 14 | 163.218 | 0.4 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 1.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.2827E-02 | -4.3687E-03 | 6.0361E-04 | -6.1039E-05 | 4.1757E-06 | -1.6285E-07 | 2.6863E-09 |
| 2 | -0.27487 | 2.9426E-02 | 2.6011E-03 | -4.4982E-03 | 1.8468E-03 | -4.5226E-04 | 5.8987E-05 | -3.0171E-06 |
| 3 | -3.5758 | -1.9675E-04 | 7.5312E-03 | -7.92E-03 | 3.9663E-03 | -9.7327E-04 | 1.1708E-04 | -5.5869E-06 |
| 4 | -6.8497 | 1.2227E-02 | 1.0629E-02 | -9.8785E-03 | 4.8238E-03 | -1.1799E-03 | 1.6254E-04 | -1.0672E-05 |
| 6 | 4.744 | 7.5666E-02 | -8.2846E-02 | 6.0877E-02 | -3.0209E-02 | 9.324E-03 | -1.5964E-03 | 1.1476E-04 |
| 7 | -25.69 | -3.5763E-02 | 2.4671E-03 | 1.3892E-02 | -1.3405E-02 | 5.7217E-03 | -1.1475E-03 | 8.2737E-05 |
| 11 | -4.7365 | -9.6618E-03 | -2.5826E-02 | 3.4039E-02 | -2.686E-02 | 1.2027E-02 | -2.8399E-03 | 2.7634E-04 |
| 12 | 18.831 | 5.4111E-02 | -3.2113E-02 | 1.907E-02 | -8.7459E-03 | 2.6649E-03 | -4.5837E-04 | 3.3067E-05 |
| 13 | -8.7738 | -1.3526E-02 | 9.508E-03 | -6.4841E-03 | 2.5277E-03 | -5.1473E-04 | 5.4914E-05 | -2.5346E-06 |
| 14 | 11.558 | -2.1479E-02 | 1.0032E-02 | -5.7302E-03 | 2.0256E-03 | -4.3325E-04 | 5.4301E-05 | -2.9586E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -88.9 | mm | 0.711 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
