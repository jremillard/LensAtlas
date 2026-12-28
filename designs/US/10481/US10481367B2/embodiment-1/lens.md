# Miniature camera lens, 7 elements, 3.968 mm, f/2.1

- lens: US10481367B2/embodiment-1
- source: US10481367B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.968
- f_number: 2.1
- half_field_deg: 37.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.968 mm at f/2.1, with a half field of
37.47 degrees.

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
- Half field: 37.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 3.117 | 0.18 | 1.7225 / 29.23 | 1 in the patent, element 1, asphere |
| 3 | 2.255 | 0.102 | air | 2 in the patent, asphere |
| 4 | 2.954 | 0.596 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -11.951 | 0.03 | air | 4 in the patent, asphere |
| 6 | 7.641 | 0.235 | 1.7225 / 29.23 | 5 in the patent, element 3, asphere |
| 7 | 6.539 | 0.421 | air | 6 in the patent, asphere |
| 8 | 12.26 | 0.456 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.637 | 0.343 | air | 8 in the patent, asphere |
| 10 | -13.168 | 1.049 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.119 | 0.02 | air | 10 in the patent, asphere |
| 12 | 7.552 | 0.509 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 4.682 | 0.2 | air | 12 in the patent, asphere |
| 14 | 6.3 | 0.377 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.327 | 1.154 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.422 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.6692 | -2.4255E-02 | -3.3436E-03 | 6.544E-03 | 4.2615E-03 | -3.8966E-03 | 7.2211E-04 | 0 |
| 3 | -1.4268 | -1.2466E-02 | -3.1986E-03 | 1.3555E-02 | 8.624E-03 | -6.071E-03 | 4.6179E-03 | 0 |
| 4 | -6.4467 | -1.6876E-02 | -2.0623E-02 | -2.1594E-02 | 1.8682E-03 | 1.3175E-02 | -1.5437E-02 | 0 |
| 5 | 115.5 | -7.1009E-02 | -1.4401E-02 | -9.9262E-03 | 1.0345E-03 | 1.7977E-03 | -3.942E-03 | 6.2527E-05 |
| 6 | 0 | -5.085E-03 | 4.5555E-03 | 3.7343E-03 | -5.733E-03 | -9.5981E-04 | -1.4477E-04 | -1.2063E-04 |
| 7 | 0 | -2.492E-03 | 9.6172E-03 | 2.4028E-03 | -1.737E-03 | -3.5765E-03 | 3.4445E-04 | -6.5665E-04 |
| 8 | -4.188 | -1.1042E-01 | -1.1134E-02 | -8.0625E-03 | 9.5952E-03 | 6.7476E-03 | 4.0205E-04 | -2.317E-03 |
| 9 | 7.9219 | -7.3E-02 | -6.3342E-03 | -6.4979E-04 | -8.6329E-04 | 2.8712E-04 | 0 | 0 |
| 10 | 4.9695 | -1.5606E-03 | 1.5058E-02 | -8.8227E-03 | -1.2237E-04 | 4.6762E-04 | 0 | 0 |
| 11 | -2.8188 | -6.7175E-02 | 1.8853E-02 | -2.0632E-03 | 6.3721E-04 | 0 | 0 | 0 |
| 12 | 8.2813 | -2.1325E-02 | 1.8423E-03 | 6.3001E-05 | -3.5086E-05 | 0 | 0 | 0 |
| 13 | -1.1123 | -1.9188E-03 | -8.2591E-05 | -4.847E-06 | 1.1332E-06 | 0 | 0 | 0 |
| 14 | -0.23567 | 2.9636E-04 | -2.0656E-04 | -1.2616E-05 | 3.4871E-07 | 0 | 0 | 0 |
| 15 | -5.173 | -1.0435E-02 | 1.926E-03 | -2.1389E-04 | 7.9717E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.968 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.3 | mm | 0.0984 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.398 | mm | 0.0352 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -68.542 | mm | 0.548 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.278 | mm | 0.0902 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.303 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.193 | mm | 0.0255 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.47 deg | 2.9935 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element4` (calculated -11.3828), `f_element6` (calculated -24.5365),
  `f_element7` (calculated -3.22633): table 13 value is about 1% off the value that follows from the
  element's own radii, thickness and index.
