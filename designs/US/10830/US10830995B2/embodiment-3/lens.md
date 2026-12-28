# Miniature camera lens, 6 elements, 3.807 mm, f/2.1

- lens: US10830995B2/embodiment-3
- source: US10830995B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.807
- f_number: 2.1
- half_field_deg: 38.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.807 mm at f/2.1, with a half field of
38.38 degrees.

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
- Half field: 38.375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.8233 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.349 | 0.029 | air | 2 in the patent, asphere |
| 4 | 1.4854 | 0.612 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -20.0352 | 0.533 | air | 4 in the patent, asphere |
| 6 | -10.1357 | 0.23 | 1.9229 / 18.9 | 5 in the patent, element 3, asphere |
| 7 | -33.6189 | 0.252 | air | 6 in the patent, asphere |
| 8 | -2.3679 | 0.688 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.7789 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.9265 | 0.585 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -9.3145 | 0.588 | air | 10 in the patent, asphere |
| 12 | -1.4778 | 0.23 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.9638 | 0.134 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.0534 | -4.7768E-02 | -8.66E-03 | 1.1192E-02 | -1.2469E-01 | 2.3304E-01 | -2.1117E-01 | 7.726E-02 |
| 3 | -3.519 | -9.0868E-03 | 2.1302E-02 | -2.3747E-01 | 3.8526E-01 | -3.6153E-01 | 1.709E-01 | -2.1346E-02 |
| 4 | -4.8703 | 8.8851E-02 | 2.8474E-04 | -1.1942E-01 | 1.7372E-01 | -7.3445E-02 | -1.7179E-02 | 1.4645E-02 |
| 5 | 31.831 | -3.7726E-02 | -1.7636E-02 | 1.0512E-01 | -2.0983E-01 | 3.0467E-01 | -2.5018E-01 | 7.5559E-02 |
| 6 | 33.572 | -1.7992E-01 | -1.2077E-02 | 7.302E-02 | -3.324E-02 | -1.2916E-02 | 4.1418E-02 | -2.6868E-02 |
| 7 | -93.754 | -1.3902E-01 | 1.15E-02 | 2.0442E-02 | 3.3261E-03 | 6.5101E-04 | -4.6732E-03 | 2.519E-03 |
| 8 | 2.5201 | 8.8741E-02 | -6.6031E-02 | 1.0661E-02 | 3.4415E-03 | -3.4755E-03 | -3.2169E-03 | 3.6352E-03 |
| 9 | -4.2811 | -7.3503E-02 | 2.0418E-02 | -6.0669E-03 | -2.1179E-03 | -3.289E-04 | 2.758E-04 | 2.5151E-04 |
| 10 | 1.377 | -5.8486E-02 | 3.0156E-03 | -3.8117E-03 | -8.1494E-04 | 1.6302E-04 | 6.1374E-05 | -4.5698E-06 |
| 11 | 22.52 | -7.7816E-03 | -1.229E-02 | 3.7379E-04 | 2.8778E-04 | 4.7129E-05 | 5.5106E-06 | -1.0347E-06 |
| 12 | -2.6484 | -5.5825E-02 | 9.8109E-03 | 1.2748E-03 | -4.1291E-05 | -3.1018E-05 | -9.6165E-06 | 2.5111E-07 |
| 13 | 3.3943 | -4.8897E-02 | 1.3371E-02 | -1.9043E-03 | 2.4211E-06 | 1.2257E-05 | 8.9576E-07 | -1.7678E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.807 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.375 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
