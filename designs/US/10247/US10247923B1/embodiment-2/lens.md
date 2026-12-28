# Miniature camera lens, 6 elements, 3.773 mm, f/2.15

- lens: US10247923B1/embodiment-2
- source: US10247923B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.773
- f_number: 2.15
- half_field_deg: 38.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.773 mm at f/2.15, with a half field of
38.21 degrees.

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
- Half field: 38.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.292 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.437 | 0.06 | air | 2 in the patent, asphere |
| 4 | 1.044 | 0.3 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 2.036 | 0.283 | air | 4 in the patent, asphere |
| 6 | 2.637 | 0.23 | 1.8467 / 23.78 | 5 in the patent, element 3, asphere |
| 7 | 1.731 | 0.134 | air | 6 in the patent, asphere |
| 8 | 6.261 | 0.672 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.909 | 0.745 | air | 8 in the patent, asphere |
| 10 | -1.688 | 0.405 | 1.8467 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -3.131 | 0.066 | air | 10 in the patent, asphere |
| 12 | 1.254 | 0.882 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.192 | 0.484 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.8925 | -3.6534E-02 | 8.5815E-02 | 1.6216E-02 | 1.9196E-02 | -1.9803E-01 | 3.1744E-01 | -1.2189E-01 |
| 3 | -7.4542 | -2.4467E-01 | 2.5438E-01 | 1.8316E-01 | -3.6678E-01 | 4.3985E-02 | 2.494E-01 | -1.0181E-02 |
| 4 | 0 | -4.4742E-01 | 2.0567E-01 | -1.5627E-01 | -1.5497E-01 | 6.646E-02 | 1.5469E-01 | -1.5082E-01 |
| 5 | 1.511 | 5.9764E-02 | -2.8723E-01 | 1.0805E-01 | 1.0609E-02 | -2.7067E-02 | -5.2583E-02 | 1.7447E-02 |
| 6 | -1.47 | -2.4309E-01 | 1.1308E-01 | -1.035E-02 | -1.7853E-03 | 1.6049E-03 | -3.9593E-04 | -6.6172E-03 |
| 7 | -0.65693 | -2.8445E-01 | 1.8103E-01 | -5.802E-02 | 6.1764E-03 | -5.5109E-04 | 3.5843E-03 | -2.1038E-03 |
| 8 | -17.612 | -3.3467E-02 | -1.6635E-02 | 4.5386E-02 | -1.1822E-02 | -5.7852E-03 | 2.9011E-03 | 1.7677E-04 |
| 9 | -0.55847 | -1.3987E-02 | -2.3733E-02 | 2.0788E-02 | -1.7254E-04 | -2.673E-03 | 8.1727E-04 | 2.2186E-03 |
| 10 | -18.819 | -2.9845E-02 | 1.0872E-02 | 9.5886E-04 | -9.737E-05 | -6.3687E-06 | 0 | 0 |
| 11 | 0 | 1.5563E-02 | 3.1342E-03 | 5.4411E-04 | 1.1238E-04 | 1.6289E-05 | 0 | 0 |
| 12 | -8.3713 | -1.1903E-01 | 2.2161E-02 | -1.6111E-03 | -5.053E-05 | -6.1098E-05 | 9.6611E-06 | 4.9209E-06 |
| 13 | -3.7608 | -6.0263E-02 | 1.5044E-02 | -2.3419E-03 | 9.4611E-05 | 1.7808E-05 | -2.2828E-06 | 6.4885E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.773 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.21 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
