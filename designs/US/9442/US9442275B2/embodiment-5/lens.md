# Wide-angle lens, 6 elements, 3.842 mm, f/2

- lens: US9442275B2/embodiment-5
- source: US9442275B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.842
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.842 mm at f/2,
with a half field of 45 degrees.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26295 | air | stop |
| 2 | 2.01931 | 0.317102 | 1.55 / 56.5 | element 1, asphere |
| 3 | 3.79637 | 0.245046 | air | asphere |
| 4 | 4.49227 | 0.339076 | 1.565 / 58 | element 2, asphere |
| 5 | 6.78379 | 0.253031 | air | asphere |
| 6 | -7.30029 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -11.3279 | 0.05 | air | asphere |
| 8 | 3.6091 | 0.319568 | 1.565 / 58 | element 4, asphere |
| 9 | 3.94566 | 0.233369 | air | asphere |
| 10 | -6.76408 | 1.713261 | 1.565 / 58 | element 5, asphere |
| 11 | -1.03668 | 0.05 | air | asphere |
| 12 | -168.766 | 0.880727 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.13569 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.471979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.49675 | -1.26891E-02 | 7.51885E-03 | -1.08733E-02 | 6.20743E-03 | 0 | 0 |
| 3 | 8.845484 | -1.84995E-02 | 4.67945E-03 | -1.69093E-03 | 2.45638E-03 | 0 | 0 |
| 4 | -32.22723 | -5.26836E-03 | -1.65236E-02 | -3.54862E-04 | 3.11203E-03 | 0 | 0 |
| 5 | 33.553729 | -8.69449E-02 | -1.78191E-02 | -1.67474E-02 | 6.63913E-03 | 0 | 0 |
| 6 | -50 | -1.29953E-02 | -4.60947E-02 | -8.0625E-03 | 3.78945E-03 | 0 | 0 |
| 7 | 15.257078 | 2.73454E-02 | 1.36909E-02 | -1.38508E-02 | 3.88053E-03 | 0 | 0 |
| 8 | -30.418957 | -2.51111E-02 | -1.76745E-02 | 1.97043E-02 | -9.08503E-03 | 0 | 0 |
| 9 | -15.8966 | -2.11592E-02 | -2.13423E-02 | 8.6675E-03 | -2.75244E-03 | 0 | 0 |
| 10 | -50 | -6.0418E-03 | 8.62126E-03 | -1.9341E-02 | 2.43783E-03 | 3.01156E-03 | -6.9509E-04 |
| 11 | -3.238257 | -4.13531E-02 | 3.88102E-04 | -9.71616E-05 | -1.14095E-04 | -8.37633E-05 | 3.79482E-05 |
| 12 | 50 | -2.10233E-02 | -1.08215E-02 | 5.6033E-05 | 4.67198E-04 | 9.45332E-05 | -3.47178E-05 |
| 13 | -6.001459 | -1.47349E-02 | 3.19715E-04 | 3.4365E-05 | -4.71066E-06 | -7.13396E-08 | 3.44204E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.842 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.3517 | mm | 0.0588 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.2717 | mm | 0.178 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.9546 | mm | 0.256 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 55.5655 | mm | 0.445 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9492 | mm | 0.0156 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.91982 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 45 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element3` (calculated -32.2187): printed focal lengths are for the 555 nm
  reference wavelength while the indices are d-line values (printed -31.95, d-line calc -32.22;
  high-dispersion element).
