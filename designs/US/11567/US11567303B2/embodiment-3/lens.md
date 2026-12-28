# Miniature camera lens, 5 elements, 5.251 mm, f/2.42

- lens: US11567303B2/embodiment-3
- source: US11567303B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.251
- f_number: 2.42
- half_field_deg: 18.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.251 mm at f/2.42, with a half
field of 18.42 degrees.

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
- Half field: 18.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.262 | air | stop in the patent, stop |
| 2 | 1.883 | 0.887 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | -35.059 | 0.131 | air | 2 in the patent, asphere |
| 4 | 48.002 | 0.272 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.293 | 1.195 | air | 4 in the patent, asphere |
| 6 | 4.75 | 0.799 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 13.387 | 0.471 | air | 6 in the patent, asphere |
| 8 | 12.872 | 0.811 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 2.559 | 0.517 | air | 8 in the patent, asphere |
| 10 | 3.828 | 0.328 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | 7.712 | 0.1 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.322 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12326 | -6.9918E-04 | 8.5374E-03 | -2.7958E-02 | 4.9389E-02 | -4.7576E-02 | 2.3286E-02 | -4.5911E-03 |
| 3 | 200 | 3.512E-02 | -2.7142E-02 | 2.4843E-02 | -2.8236E-02 | 2.2847E-02 | -9.4356E-03 | 1.5175E-03 |
| 4 | -200 | 2.4428E-02 | -3.3E-02 | 5.6803E-02 | -8.1831E-02 | 8.1203E-02 | -4.0101E-02 | 7.4197E-03 |
| 5 | 6.5076 | -5.8985E-03 | -1.6645E-02 | 6.0309E-02 | -1.0795E-01 | 1.1871E-01 | -6.1671E-02 | 1.0734E-02 |
| 6 | -7.8315 | -2.8044E-03 | 2.2675E-02 | -4.8826E-02 | 6.1616E-02 | -4.3697E-02 | 1.8212E-02 | -3.203E-03 |
| 7 | -265.41 | -3.8023E-02 | 6.6788E-02 | -9.4816E-02 | 7.0407E-02 | -2.361E-02 | 1.6268E-03 | 1.2771E-03 |
| 8 | 23.268 | -1.7208E-01 | 1.5253E-01 | -1.1175E-01 | 2.3769E-02 | 1.4866E-02 | -7.3179E-03 | 8.9391E-04 |
| 9 | -6.9243 | -1.5058E-01 | 1.187E-01 | -4.1372E-02 | -8.3486E-03 | 1.0537E-02 | -2.7164E-03 | 2.2868E-04 |
| 10 | -53.372 | 1.5905E-01 | -5.2199E-01 | 3.9941E-01 | -8.7072E-02 | -4.3698E-02 | 2.5068E-02 | -3.4282E-03 |
| 11 | 15.07 | 2.6267E-01 | -6.4135E-01 | 5.782E-01 | -2.8613E-01 | 7.9937E-02 | -1.1857E-02 | 7.2649E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.251 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.42 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
