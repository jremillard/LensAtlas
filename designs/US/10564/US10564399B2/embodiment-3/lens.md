# Miniature camera lens, 6 elements, 4.865 mm, f/2

- lens: US10564399B2/embodiment-3
- source: US10564399B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.865
- f_number: 2
- half_field_deg: 35.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.865 mm at f/2, with a half field of 35.83
degrees.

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
- Half field: 35.825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.333 | air | stop in the patent, stop |
| 2 | 1.839 | 0.545 | 1.761524 / 70.28 | 1 in the patent, element 1, asphere |
| 3 | 4.539 | 0.095 | air | 2 in the patent, asphere |
| 4 | 6.997 | 0.533 | 1.516345 / 44.85 | 3 in the patent, element 2, asphere |
| 5 | 18.584 | 0.092 | air | 4 in the patent, asphere |
| 6 | 8.436 | 0.21 | 1.800213 / 40.61 | 5 in the patent, element 3, asphere |
| 7 | 2.47 | 0.165 | air | 6 in the patent, asphere |
| 8 | 7.252 | 0.575 | 1.831248 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 2641.288 | 0.489 | air | 8 in the patent, asphere |
| 10 | -3.337 | 0.406 | 1.785673 / 24.17 | 9 in the patent, element 5, asphere |
| 11 | -13.024 | 0.041 | air | 10 in the patent, asphere |
| 12 | 1.917 | 0.878 | 1.702423 / 70.16 | 11 in the patent, element 6, asphere |
| 13 | 1.759333 | 0.541 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.538 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17792 | -2.3428679E-02 | 5.600768E-03 | -1.536485E-02 | 7.887866E-03 | -9.343004E-03 | 4.600692E-03 | -2.95784E-04 |
| 3 | 5.8649 | -2.5524061E-02 | -4.458618E-02 | 3.6577255E-02 | 2.474197E-03 | -1.3284778E-02 | 4.243185E-03 | 1.83464E-04 |
| 4 | 3.4598 | 2.6548358E-02 | -3.3989458E-02 | 1.2486726E-02 | 4.7489126E-02 | -2.4711465E-02 | -9.67795E-04 | 2.62374E-05 |
| 5 | 205.78 | -1.5827241E-02 | 9.938978E-03 | -1.2989503E-01 | 7.3938551E-02 | 1.5427879E-02 | -1.4848693E-02 | 9.60748E-05 |
| 6 | 27.664 | -1.0919416E-01 | 1.235441E-02 | -3.6438632E-02 | -3.6019395E-02 | 8.8338743E-02 | -3.0494264E-02 | -3.31314E-05 |
| 7 | -22.218 | -9.420751E-03 | 3.9760992E-02 | -1.382873E-01 | 2.0356668E-01 | -1.3072847E-01 | 3.1983754E-02 | 6.41899E-05 |
| 8 | -159.11 | 1.1283218E-02 | -1.9144989E-02 | 6.166206E-02 | -6.1406932E-02 | -1.11819E-03 | 2.5533383E-02 | -1.2474445E-02 |
| 9 | 4802500 | -1.0086879E-02 | -7.5129033E-02 | 1.2764499E-01 | -9.7686922E-02 | 4.2324392E-02 | -6.507931E-03 | 2.55629E-04 |
| 10 | -4.3466 | 1.5219093E-01 | -3.0390546E-01 | 3.5033004E-01 | -4.2806441E-01 | 3.1908574E-01 | -1.1493958E-01 | 1.1847723E-02 |
| 11 | 59.035 | -1.3257528E-01 | 2.0809023E-01 | -2.6233508E-01 | 1.7514184E-01 | -6.4791754E-02 | 1.27E-02 | -1.05E-03 |
| 12 | -54.218 | -1.3257528E-01 | 3.2838504E-02 | -2.971369E-03 | 1.08582E-04 | 4.96E-05 | 1.39E-06 | -2E-06 |
| 13 | -18.606 | -1.515019E-01 | 1.5248461E-02 | -3.12978E-03 | 1.79049E-04 | 1.44E-05 | 8.06E-07 | -4.1E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.865 | mm | 0.0195 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.825 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 1.42167): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
