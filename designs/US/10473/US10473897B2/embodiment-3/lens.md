# Miniature camera lens, 7 elements, 3.801 mm, f/2.3

- lens: US10473897B2/embodiment-3
- source: US10473897B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.3
- half_field_deg: 38.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.801 mm at f/2.3, with a half field of
38.46 degrees.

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
- Half field: 38.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 43.785 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 16.083 | 0.189 | air | 2 in the patent, asphere |
| 4 | 2.76 | 0.421 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.318 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.188 | 0.209 | 1.7174 / 29.5 | 5 in the patent, element 3, asphere |
| 7 | 2.678 | 0.532 | air | 6 in the patent, asphere |
| 8 | 9.869 | 0.475 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 3.779 | 0.127 | air | 8 in the patent, asphere |
| 10 | -10.349 | 1.273 | 1.5388 / 56.07 | 9 in the patent, element 5, asphere |
| 11 | -0.821 | 0.02 | air | 10 in the patent, asphere |
| 12 | 25.858 | 0.2 | 1.9108 / 35.25 | 11 in the patent, element 6, asphere |
| 13 | 4.15 | 0.457 | air | 12 in the patent, asphere |
| 14 | 9.162 | 0.2 | 1.5388 / 56.07 | 13 in the patent, element 7, asphere |
| 15 | 0.969 | 0.464 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.6554E-02 | 6.5815E-02 | -4.1134E-02 | 5.8874E-03 | -4.9396E-02 | 9.0729E-02 | -4.4304E-02 |
| 3 | 69.003 | -7.6686E-02 | 9.184E-02 | 3.5162E-02 | -2.2472E-01 | 1.0575E-01 | 1.7026E-01 | -1.4231E-01 |
| 4 | -13.978 | 1.9824E-02 | -1.9725E-02 | -1.4842E-03 | -8.7673E-02 | -8.3678E-02 | 2.2685E-01 | -1.5445E-01 |
| 5 | -23.147 | -6.428E-02 | -5.257E-02 | 9.9307E-02 | -1.827E-01 | 2.3935E-02 | 1.2654E-01 | -8.5703E-02 |
| 6 | 0 | -5.101E-02 | -5.2093E-02 | 8.7148E-02 | -6.4771E-02 | -1.1827E-02 | 7.1724E-02 | -3.2182E-02 |
| 7 | 0 | -6.5863E-02 | -4.8318E-02 | 5.3123E-02 | -2.4709E-02 | -3.484E-02 | 4.669E-02 | -1.3266E-02 |
| 8 | -174.17 | -1.1458E-01 | -1.3229E-02 | -2.228E-02 | 2.6071E-02 | 1.5359E-02 | -2.9026E-02 | 1.1086E-02 |
| 9 | 5.2298 | -1.0506E-01 | 2.3815E-03 | 2.9972E-03 | 6.9637E-04 | 1.7775E-03 | -9.7191E-04 | 1.4697E-04 |
| 10 | 26.94 | 1.9906E-03 | 2.2443E-02 | -8.5675E-03 | 1.5043E-04 | 1.0429E-03 | 6.0207E-05 | -1.7069E-04 |
| 11 | -3.4846 | -6.5714E-02 | 3.3344E-02 | -4.9838E-04 | -4.0351E-04 | -1.0445E-04 | -2.8192E-05 | 6.1658E-06 |
| 12 | 125.5 | -1.7111E-02 | -1.4576E-03 | -3.4154E-04 | -2.5163E-04 | 2.3494E-05 | 1.0665E-05 | 1.0508E-06 |
| 13 | -70.657 | -1.6635E-02 | -1.8045E-03 | -1.5464E-04 | 1.9158E-05 | 6.3431E-06 | 1.4794E-06 | 2.9459E-07 |
| 14 | -131.65 | -4.2519E-02 | 2.3484E-03 | 2.8245E-04 | 1.7048E-05 | -2.9079E-07 | -2.3431E-07 | -8.607E-08 |
| 15 | -6.6032 | -3.1889E-02 | 4.1587E-03 | -3.4106E-04 | -2.1011E-06 | 6.5375E-07 | 1.8909E-07 | -2.4458E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.63 | mm | 0.301 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.724 | mm | 0.0298 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.947 | mm | 0.224 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.331 | mm | 0.0746 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.575 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.424 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.022 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.46 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -37.9775), `f_element4` (calculated -9.41758): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
