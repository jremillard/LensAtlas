# Wide-angle lens, 5 elements, 2.32 mm, f/2.25

- lens: US9310587B2/embodiment-5
- source: US9310587B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.25
- half_field_deg: 45.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.32 mm at f/2.25, with a half field of 45.3 degrees.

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
- Half field: 45.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop |
| 2 | -314.504 | 0.353 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.676 | 0.05 | air | asphere |
| 4 | 2.027 | 0.242 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.38 | 0.21 | air | asphere |
| 6 | -22.925 | 0.644 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.419 | 0.1 | air | asphere |
| 8 | -0.533 | 0.25 | 1.65 / 21.5 | element 4, asphere |
| 9 | -0.758 | 0.077 | air | asphere |
| 10 | 0.999 | 0.654 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.963 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.514 / 56.8 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -1.5658E-01 | -4.7768E-02 | -1.2326E+00 | 2.3944E+00 | -7.5141E-01 | -3.5348E+00 | -1.2186E+01 |
| 3 | -14.007 | -3.2929E-01 | -1.6652E-01 | 3.428E-01 | -6.6623E-01 | -6.8155E+00 | 3.5099E+01 | -4.4635E+01 |
| 4 | -45.45 | 5.2199E-01 | -2.7267E+00 | 7.4478E+00 | -1.6886E+01 | 2.6116E+01 | -2.1301E+01 | 6.121E+00 |
| 5 | -12.791 | 2.3991E-01 | -5.5259E-01 | -8.5169E-02 | -2.1113E-01 | 2.6348E+00 | -4.1745E+00 | 1.9795E+00 |
| 6 | 0 | -1.8354E-01 | 6.8784E-01 | -1.9305E+00 | 5.0387E+00 | -9.5425E+00 | 8.9411E+00 | -3.0305E+00 |
| 7 | -0.27956 | -1.7546E-01 | 6.0279E-01 | -1.249E+00 | 1.3407E+00 | -5.9901E-01 | -2.4864E-01 | 3.1462E-01 |
| 8 | -1.9254 | 8.785E-01 | -1.9482E+00 | 3.9172E+00 | -5.7105E+00 | 5.314E+00 | -2.8167E+00 | 6.4394E-01 |
| 9 | -1.806 | 5.4632E-01 | -7.7686E-01 | 1.1073E+00 | -9.2314E-01 | 4.3948E-01 | -1.0135E-01 | 3.6198E-03 |
| 10 | -3.5312 | -2.1565E-01 | 9.3929E-02 | -1.338E-01 | 1.6184E-01 | -1.0241E-01 | 3.2958E-02 | -4.3239E-03 |
| 11 | -3.2924 | -9.2882E-02 | -1.4243E-02 | 3.5061E-02 | -2.0554E-02 | 6.0594E-03 | -9.3056E-04 | 5.8258E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.09 | mm | 0.0727 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
