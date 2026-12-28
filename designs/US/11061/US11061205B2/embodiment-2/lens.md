# Miniature camera lens, 6 elements, 4.265 mm, f/1.9

- lens: US11061205B2/embodiment-2
- source: US11061205B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.265
- f_number: 1.9
- half_field_deg: 39.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.265 mm at f/1.9, with a half field of
39.47 degrees.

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
- Half field: 39.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.315 | air | stop in the patent, stop |
| 2 | 1.899 | 0.403 | 1.679 / 70.001 | 1 in the patent, element 1, asphere |
| 3 | 3.169 | 0.141 | air | 2 in the patent, asphere |
| 4 | 6.324 | 0.456 | 1.641 / 70 | 3 in the patent, element 2, asphere |
| 5 | 33.275 | 0.06 | air | 4 in the patent, asphere |
| 6 | 6.75 | 0.446 | 2.098 / 27.539 | 5 in the patent, element 3, asphere |
| 7 | 3.254 | 0.185 | air | 6 in the patent, asphere |
| 8 | 7.525 | 0.422 | 1.552 / 68.437 | 7 in the patent, element 4, asphere |
| 9 | -10.707 | 0.407 | air | 8 in the patent, asphere |
| 10 | -5.232 | 0.301 | 2.099 / 35.982 | 9 in the patent, element 5, asphere |
| 11 | -10.655 | 0.262 | air | 10 in the patent, asphere |
| 12 | 1.417 | 0.914 | 1.559 / 40 | 11 in the patent, element 6, asphere |
| 13 | 1.523 | 0.612 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.608 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18544 | -1.2955096E-02 | 6.106614E-03 | -1.2580614E-02 | 1.4678634E-02 | -9.67275E-03 | 3.965456E-03 | -1.081531E-03 |
| 3 | 3.4251 | -2.0759999E-02 | -4.823534E-02 | 3.7919533E-02 | 5.945225E-03 | -1.2789696E-02 | 3.7554E-03 | -1.459157E-03 |
| 4 | 7.5438 | 2.0926821E-02 | -3.1466819E-02 | 8.446363E-03 | 4.264702E-02 | -2.5063157E-02 | 1.2844E-05 | 7.16206E-04 |
| 5 | 711.88 | 1.443559E-03 | 3.3584002E-02 | -1.1705262E-01 | 7.5816641E-02 | 1.3132468E-02 | -1.6384281E-02 | -5.40223E-04 |
| 6 | 24.87 | -7.972639E-02 | 1.7772885E-02 | -3.9708132E-02 | -3.6039604E-02 | 8.4348067E-02 | -3.1907964E-02 | 1.81901E-04 |
| 7 | -19.913 | -5.65688E-03 | 4.0352165E-02 | -1.4603363E-01 | 1.9461966E-01 | -1.2516115E-01 | 3.3948726E-02 | -6.06407E-04 |
| 8 | -40.988 | -1.471215E-02 | 3.78509E-04 | 6.8632198E-02 | -6.2754251E-02 | -3.758474E-03 | 2.6787606E-02 | -9.724667E-03 |
| 9 | 53.163 | -9.126104E-03 | -8.053106E-02 | 1.273326E-01 | -9.6306336E-02 | 4.2346426E-02 | -7.132326E-03 | -3.14422E-04 |
| 10 | -12.536 | 1.0874363E-01 | -2.8287574E-01 | 3.9252915E-01 | -4.3964889E-01 | 3.0478683E-01 | -1.1599626E-01 | 1.8109453E-02 |
| 11 | -3.0321 | -1.1257106E-01 | 2.0624785E-01 | -2.6271666E-01 | 1.7456454E-01 | -6.5173416E-02 | 1.27E-02 | -9.74E-04 |
| 12 | -9.6136 | -1.1257106E-01 | 2.9532743E-02 | -3.484065E-03 | 3.59117E-05 | 4.49E-05 | 2.5E-06 | -1.02E-06 |
| 13 | -4.4212 | -1.2140278E-01 | 1.9004374E-02 | -2.812888E-03 | 1.74153E-04 | 2.03E-06 | -7.01E-07 | 2.08E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.265 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.465 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.3876): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
