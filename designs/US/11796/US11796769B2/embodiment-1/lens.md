# Miniature camera lens, 5 elements, 5.36 mm, f/2.2

- lens: US11796769B2/embodiment-1
- source: US11796769B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.36
- f_number: 2.2
- half_field_deg: 31.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.36 mm at f/2.2, with a half field
of 31.46 degrees.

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
- Half field: 31.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop in the patent, stop |
| 2 | 2.138 | 1.008 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -12.262 | 0.209 | air | 2 in the patent, asphere |
| 4 | -6.861 | 0.343 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 6.07 | 0.42 | air | 4 in the patent, asphere |
| 6 | 9.645 | 0.374 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 69.977 | 0.202 | air | 6 in the patent, asphere |
| 8 | -3.588 | 0.487 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -2.334 | 1.234 | air | 8 in the patent, asphere |
| 10 | 4.937 | 0.53 | 1.5236 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.678 | 0.492 | air | 10 in the patent, asphere |
| 12 | infinity | 0.276 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.433 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.07292 | -8.2604E-03 | -8.0601E-03 | 6.2792E-03 | -1.2849E-02 | 9.5222E-03 | -4.4923E-03 | 8.4881E-04 |
| 3 | 41.801 | -3.9455E-02 | 3.0051E-02 | -1.876E-02 | -7.2923E-03 | 1.3112E-02 | -5.5542E-03 | 7.863E-04 |
| 4 | -67.344 | -4.7994E-02 | 1.4865E-01 | -1.3928E-01 | 6.6204E-02 | -3.9539E-03 | -6.5629E-03 | 1.6769E-03 |
| 5 | 23.642 | -3.9107E-02 | 1.3906E-01 | -1.4121E-01 | 7.8137E-02 | -2.3439E-02 | 3.5221E-03 | -2.0698E-04 |
| 6 | -39.17 | -1.3834E-01 | 2.8487E-02 | 1.1673E-03 | -7.3972E-02 | 8.0097E-02 | -4.6951E-02 | 1.2873E-02 |
| 7 | -59.433 | -1.3226E-01 | 3.4368E-02 | 2.1407E-02 | -7.7644E-02 | 8.6302E-02 | -5.3502E-02 | 1.8444E-02 |
| 8 | -16.881 | -1.0277E-01 | 7.9252E-02 | -1.9305E-03 | -8.149E-03 | 8.3639E-04 | 4.7866E-04 | -9.1617E-05 |
| 9 | -0.9145 | -2.5631E-02 | 3.7692E-02 | -1.16E-02 | 7.8985E-03 | -3.6712E-03 | 7.3678E-04 | -5.5631E-05 |
| 10 | -1.349 | -1.8733E-01 | 8.2442E-02 | -2.8028E-02 | 6.4218E-03 | -8.5241E-04 | 5.9708E-05 | -1.7381E-06 |
| 11 | -6.527 | -7.6671E-02 | 2.9945E-02 | -8.5314E-03 | 1.5158E-03 | -1.6248E-04 | 9.4705E-06 | -2.2044E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | -2.5811E-03 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.36 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.418 | mm | 0.0273 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.779 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.735 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.759 | mm | 0.0861 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.128 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.46 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -4.8215): table 13 f2 does not follow from the printed
  radii, thickness and index 1.661 (gives -4.82).
- **Doubtful value** `f_element3` (calculated 16.8826): table 13 f3 does not follow from the printed
  data (gives 16.88); same ratio as f2, patent apparently used a slightly higher index.
