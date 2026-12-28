# Miniature camera lens, 6 elements, 4.5 mm, f/1.9

- lens: US11054610B2/embodiment-2
- source: US11054610B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 1.9
- half_field_deg: 37.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.5 mm at f/1.9, with a half field of
37.97 degrees.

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
- Half field: 37.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.316 | air | stop in the patent, stop |
| 2 | 2.027 | 0.314 | 2.1926 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.287 | 0.14 | air | 2 in the patent, asphere |
| 4 | 15.098 | 0.567 | 1.5119 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 45.756 | 0.035 | air | 4 in the patent, asphere |
| 6 | 6.425 | 0.24 | 1.8273 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.695 | 0.231 | air | 6 in the patent, asphere |
| 8 | 14.109 | 0.344 | 1.5116 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -10.073 | 0.319 | air | 8 in the patent, asphere |
| 10 | -5.048 | 0.561 | 1.6796 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -7.918 | 0.368 | air | 10 in the patent, asphere |
| 12 | 1.244 | 0.693 | 1.4121 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.088435 | 0.588 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.589 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19428 | -1.4528682E-02 | 5.963228E-03 | -1.2017472E-02 | 1.4930956E-02 | -9.85098E-03 | 3.659462E-03 | -1.28E-03 |
| 3 | 3.352 | -2.1168476E-02 | -4.6431989E-02 | 3.7915429E-02 | 5.471377E-03 | -1.3377262E-02 | 3.416628E-03 | -1.481558E-03 |
| 4 | -7.4868 | 1.3956828E-02 | -3.2737058E-02 | 1.0660584E-02 | 4.6092143E-02 | -2.3887357E-02 | -1.421626E-03 | -5.06036E-04 |
| 5 | 1181.5 | -1.204678E-02 | 8.998365E-03 | -1.2932576E-01 | 7.4631838E-02 | 1.5165435E-02 | -1.4477992E-02 | 4.54E-04 |
| 6 | 13.36 | -1.1473892E-01 | 5.765217E-03 | -3.5901396E-02 | -3.1967342E-02 | 8.6564387E-02 | -3.1418439E-02 | 2.19717E-06 |
| 7 | -12.62 | -9.962137E-03 | 3.7420553E-02 | -1.2903816E-01 | 1.956729E-01 | -1.2991698E-01 | 3.2647371E-02 | 9.95248E-04 |
| 8 | -198.39 | -2.8167702E-02 | -1.441613E-03 | 8.1202517E-02 | -5.6282274E-02 | -3.144975E-03 | 2.4614423E-02 | -1.37E-02 |
| 9 | 30.774 | -2.370897E-02 | -6.5897652E-02 | 1.3022444E-01 | -9.7139362E-02 | 4.1533535E-02 | -7.361725E-03 | -1.39E-04 |
| 10 | -164.36 | 1.0500942E-01 | -2.9262983E-01 | 3.9551527E-01 | -4.3808474E-01 | 3.0509563E-01 | -1.16E-01 | 1.8076787E-02 |
| 11 | -219.96 | -1.036536E-01 | 2.0537758E-01 | -2.6256693E-01 | 1.7472396E-01 | -6.5162892E-02 | 1.2646833E-02 | -9.9E-04 |
| 12 | -8.8032 | -1.036536E-01 | 2.9109531E-02 | -3.47951E-03 | 4.3132E-05 | 4.765E-05 | 2.97386E-06 | -9.75E-07 |
| 13 | -4.7526 | -1.3187038E-01 | 1.6832182E-02 | -2.68007E-03 | 1.88E-04 | 2.84E-06 | -7.61E-07 | 3.12E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.97 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
