# Wide-angle lens, 6 elements, 1.63 mm, f/2.2

- lens: US12411308B2/embodiment-4
- source: US12411308B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 2.2
- half_field_deg: 75.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 6
elements and 10 aspheric surfaces. The focal length is 1.63 mm at f/2.2, with a half field of 75.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.185 | 1.689 | 1.544 / 56 | element 1, asphere |
| 2 | 2.186 | 1.507 | air | asphere |
| 3 | -15.275 | 2.929 | 1.661 / 20.4 | element 2, asphere |
| 4 | -7.742 | 0.439 | air | asphere |
| 5 | infinity | 0.218 | air | stop |
| 6 | -4.1 | 0.909 | 1.773 / 49.6 | element 3 |
| 7 | -2.469 | 0.093 | air |  |
| 8 | 3.443 | 1.635 | 1.544 / 56 | element 4, asphere |
| 9 | -2.548 | 0.097 | air | asphere |
| 10 | -3.197 | 0.528 | 1.661 / 20.4 | element 5, asphere |
| 11 | 2.982 | 0.1 | air | asphere |
| 12 | 3.144 | 1.595 | 1.544 / 56 | element 6, asphere |
| 13 | -10.264 | 0.334 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.9727E-03 | -2.2374E-04 | 6.4865E-06 | -9.0668E-08 | 1.764E-10 | 6.8234E-12 |
| 2 | 0 | -1.1483E-03 | -1.198E-03 | 1.3153E-03 | -2.5137E-04 | -1.8944E-06 | -7.0882E-07 |
| 3 | 0 | -1.3516E-02 | 2.5645E-04 | 6.3664E-05 | 2.0044E-05 | -3.3125E-06 | 3.5748E-07 |
| 4 | 0 | 1.1132E-02 | 6.1876E-03 | 1.9481E-03 | -5.9241E-03 | 5.7376E-03 | -1.3848E-03 |
| 8 | 0 | -2.5656E-03 | 1.303E-03 | -5.2569E-04 | 8.836E-05 | -1.6561E-05 | -1.0467E-05 |
| 9 | 0 | -3.6569E-03 | 8.0258E-04 | 2.9238E-04 | -2.4644E-05 | -1.5776E-05 | 5.851E-07 |
| 10 | 0 | -1.5895E-02 | -1.5669E-03 | 1.2168E-03 | -3.7971E-04 | 1.1025E-05 | 2.0975E-05 |
| 11 | 0 | -1.8696E-02 | 3.0348E-03 | 3.4769E-04 | -1.9837E-04 | -1.6772E-06 | 9.3389E-07 |
| 12 | 0 | -1.4572E-02 | 5.5254E-03 | -8.2186E-04 | 5.1995E-05 | 1.7466E-06 | 3.8029E-08 |
| 13 | 0 | 6.5642E-03 | 3.558E-03 | -3.3664E-04 | -1.1634E-04 | 1.5802E-05 | 5.5785E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.38 | mm | 0.163 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 20.5676): table prints 20.38, nd 1.661 gives 20.57;
  the patent's value corresponds to about n=1.667.
