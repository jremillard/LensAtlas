# Miniature camera lens, 5 elements, 6.665 mm, f/2.42

- lens: US11567303B2/embodiment-1
- source: US11567303B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.665
- f_number: 2.42
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.665 mm at f/2.42, with a half
field of 16.8 degrees.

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
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.57 | air | stop in the patent, stop |
| 2 | 1.82 | 0.948 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -36.706 | 0.128 | air | 2 in the patent, asphere |
| 4 | -140.049 | 0.306 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.323 | 1.099 | air | 4 in the patent, asphere |
| 6 | 3.633 | 0.394 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 5.479 | 0.65 | air | 6 in the patent, asphere |
| 8 | -1012.696 | 0.508 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 2.618 | 0.58 | air | 8 in the patent, asphere |
| 10 | -19.399 | 0.993 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -6.644 | 0.065 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.521 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.055863 | -3.4947E-03 | 4.954E-03 | -7.2513E-03 | 4.1792E-03 | -3.851E-04 | -3.5755E-04 | 2.9529E-05 |
| 3 | 48.796 | 2.4033E-02 | -4.1666E-03 | 5.6823E-03 | -1.9814E-03 | 8.6482E-05 | -9.6068E-04 | 3.7722E-04 |
| 4 | 150.56 | 1.3953E-02 | 6.4358E-03 | 4.2012E-03 | -1.6216E-03 | -6.8356E-04 | -3.4753E-04 | 3.6135E-04 |
| 5 | 6.4323 | -1.9233E-02 | 1.3209E-02 | 1.0112E-03 | -5.774E-03 | 4.0708E-03 | 2.8014E-03 | -2.6787E-03 |
| 6 | -6.1603 | -1.225E-02 | 1.0753E-02 | 4.1609E-03 | 7.4154E-03 | -1.5773E-03 | -1.699E-03 | 5.5426E-04 |
| 7 | -31.121 | -1.3936E-02 | 2.3955E-02 | -9.6348E-03 | 2.5589E-02 | 4.9157E-05 | -1.1342E-02 | 4.8122E-03 |
| 8 | 150.05 | -2.0691E-01 | 5.7083E-02 | 1.6983E-02 | -1.366E-02 | -1.1106E-04 | -6.657E-04 | 4.877E-04 |
| 9 | -16.386 | -9.7792E-02 | 3.6698E-02 | 1.7589E-03 | -3.5986E-03 | -5.8718E-04 | 5.9875E-04 | -8.5179E-05 |
| 10 | 34.246 | -4.4381E-02 | 7.9819E-03 | -3.6058E-04 | -3.1243E-05 | 4.4113E-05 | 1.5333E-06 | -5.0494E-07 |
| 11 | -57.423 | -6.1392E-02 | 1.2297E-02 | -2.4687E-03 | 1.2786E-04 | -5.6115E-07 | -3.9854E-06 | 1.8039E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.665 | mm | 0.0267 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.8 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
