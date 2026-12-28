# Miniature camera lens, 6 elements, 3.736 mm, f/2

- lens: US10613294B2/embodiment-2
- source: US10613294B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.736
- f_number: 2
- half_field_deg: 43.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.736 mm at f/2, with a half field of 43.23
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
- Half field: 43.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.246 | air | stop in the patent, stop |
| 2 | 1.782 | 0.434 | 1.7016 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | 3.245 | 0.295 | air | 2 in the patent, asphere |
| 4 | 12.303 | 0.358 | 1.514 / 56.8 | 3 in the patent, element 2, asphere |
| 5 | -21.886 | 0.117 | air | 4 in the patent, asphere |
| 6 | -1662.61 | 0.398 | 1.7654 / 20.5 | 5 in the patent, element 3, asphere |
| 7 | -45.123 | 0.215 | air | 6 in the patent, asphere |
| 8 | -3.129 | 0.669 | 2.2 / 48.35 | 7 in the patent, element 4, asphere |
| 9 | -1.78 | 0.101 | air | 8 in the patent, asphere |
| 10 | -1.564 | 0.25 | 2.0964 / 25.6 | 9 in the patent, element 5, asphere |
| 11 | -4.816 | 0.303 | air | 10 in the patent, asphere |
| 12 | 1.641 | 1.011 | 1.6507 / 25.72 | 11 in the patent, element 6, asphere |
| 13 | 1.780361 | 0.504 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.493 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.60618 | -3.981791E-03 | 6.264354E-03 | -1.2351797E-02 | 1.3557025E-02 | -1.1608185E-02 | 1.491913E-03 | -4.14627E-04 |
| 3 | 1.5277 | 7.009519E-03 | -3.715036E-03 | -4.335198E-03 | -2.744787E-03 | -7.525764E-03 | 5.061572E-03 | -1.1959058E-02 |
| 4 | -532.34 | -9.413682E-03 | -5.3652352E-02 | -6.279656E-03 | 3.0424329E-02 | -7.1440996E-02 | 2.7439506E-02 | -5.115334E-03 |
| 5 | 162.08 | -8.2153491E-02 | -4.286048E-02 | -3.3763359E-02 | 5.9320811E-02 | -5.6302886E-02 | 2.7664834E-02 | -3.24144E-03 |
| 6 | -12853000000000000000000 | -6.744105E-02 | -4.7675153E-02 | -3.7173969E-02 | 5.98647E-04 | 1.8973149E-02 | -4.596947E-03 | -4.400528E-03 |
| 7 | -45215 | -3.8771937E-02 | 6.6442381E-02 | -1.3999673E-01 | 1.4244149E-01 | -9.0055626E-02 | 2.0387625E-02 | 3.410448E-03 |
| 8 | 4.3578 | -2.1910793E-02 | 2.9016613E-02 | 6.2532243E-02 | -5.8125541E-02 | -1.0060427E-02 | 2.3291018E-02 | -4.553235E-03 |
| 9 | -0.27172 | 1.1123939E-02 | -3.4358246E-02 | 5.4176828E-02 | -3.9604005E-02 | 1.5024455E-02 | -2.993571E-03 | 3.26891E-04 |
| 10 | -2.4822 | 2.7156064E-02 | -1.9231226E-01 | 3.6647073E-01 | -4.357759E-01 | 3.0360844E-01 | -1.1070406E-01 | 1.601262E-02 |
| 11 | 0.25652 | -1.6375213E-01 | 2.4327403E-01 | -2.5581727E-01 | 1.7071328E-01 | -6.3998953E-02 | 1.23E-02 | -9.53E-04 |
| 12 | -9.7767 | -1.6375213E-01 | 3.1508393E-02 | -1.94429E-03 | -2.63542E-04 | 8.93E-06 | 6.61E-06 | -5.48E-07 |
| 13 | -4.5709 | -1.2312746E-01 | 1.7655595E-02 | -2.993932E-03 | 2.97932E-04 | -1.67E-05 | 4.8E-07 | -6.53E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.736 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.23 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.25835): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
