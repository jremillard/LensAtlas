# Miniature camera lens, 7 elements, 3.89 mm, f/2.3

- lens: US10481367B2/embodiment-3
- source: US10481367B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.3
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.89 mm at f/2.3, with a half field of
38.35 degrees.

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
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 49.801 | 0.2 | 1.8052 / 25.46 | 1 in the patent, element 1, asphere |
| 3 | 18.676 | 0.102 | air | 2 in the patent, asphere |
| 4 | 3.117 | 0.5 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -11.257 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.876 | 0.289 | 1.8052 / 25.46 | 5 in the patent, element 3, asphere |
| 7 | 3.247 | 0.388 | air | 6 in the patent, asphere |
| 8 | 16.638 | 0.518 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.52 | 0.321 | air | 8 in the patent, asphere |
| 10 | -14.764 | 1.049 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.175 | 0.02 | air | 10 in the patent, asphere |
| 12 | 12.924 | 0.589 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 3.458 | 0.25 | air | 12 in the patent, asphere |
| 14 | 5.9368 | 0.563 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.5441 | 0.8 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.213 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2409.9 | -8.0774E-03 | -1.4764E-02 | 7.7933E-03 | 1.3383E-02 | -6.0726E-04 | -8.9396E-03 | 0 |
| 3 | 151.62 | -7.1356E-03 | 2.8798E-03 | 8.4016E-03 | 1.5917E-02 | 1.6351E-02 | -2.1575E-02 | 0 |
| 4 | -4.1435 | -6.7207E-03 | -4.857E-03 | -4.1828E-04 | 8.4168E-03 | 9.2036E-03 | -1.1508E-02 | 0 |
| 5 | 84.792 | -6.8042E-02 | 5.6237E-03 | -8.6076E-03 | 1.4449E-03 | 7.5493E-04 | -6.3651E-03 | 2.2147E-03 |
| 6 | 0 | -3.5413E-03 | 1.2367E-03 | 4.1613E-03 | -8.1635E-03 | -3.0015E-03 | -7.9213E-04 | -9.8633E-04 |
| 7 | 0 | -4.6286E-03 | 7.4097E-03 | -1.3554E-03 | -3.0499E-03 | -4.7524E-03 | -8.4909E-04 | -3.2385E-04 |
| 8 | -505.75 | -1.1221E-01 | -1.357E-02 | -7.7661E-03 | 1.0602E-02 | 7.0457E-03 | 2.2778E-04 | -2.682E-03 |
| 9 | 8.4352 | -7.7391E-02 | -5.155E-03 | -6.7818E-04 | -9.4333E-04 | 2.7661E-04 | 0 | 0 |
| 10 | 57.858 | -5.0075E-03 | 1.4054E-02 | -9.0754E-03 | -1.3973E-04 | 4.6024E-04 | 0 | 0 |
| 11 | -2.7431 | -6.8035E-02 | 2.0665E-02 | -2.1596E-03 | 4.8355E-04 | 0 | 0 | 0 |
| 12 | 14.684 | -1.759E-02 | 1.8597E-03 | -5.5074E-06 | -6.751E-05 | 0 | 0 | 0 |
| 13 | -2.2206 | -3.4584E-03 | -1.5871E-04 | -1.4692E-05 | -2.7034E-06 | 0 | 0 | 0 |
| 14 | -0.23261 | 9.8339E-05 | -2.53E-04 | -1.2192E-05 | 2.2963E-06 | 0 | 0 | 0 |
| 15 | -5.5214 | -1.0674E-02 | 1.9979E-03 | -2.0937E-04 | 8.1256E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.957 | mm | 0.296 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.524 | mm | 0.0362 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.051 | mm | 0.248 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.319 | mm | 0.0746 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.314 | mm | 0.0185 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.928 | mm | 0.0714 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.042 | mm | 0.0323 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.355 deg | 2.9935 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element4` (calculated -9.40618), `f_element6` (calculated -9.01703),
  `f_element7` (calculated -4.08161): table 13 value is about 1% off the value that follows from the
  element's own radii, thickness and index.
