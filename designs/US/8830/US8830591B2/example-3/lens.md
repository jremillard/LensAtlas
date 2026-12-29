# Miniature camera lens, 5 elements, 1 mm, f/2

- lens: US8830591B2/example-3
- source: US8830591B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 112.233 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.496 | 0.2721 | 1.53389 / 56 | element 1, asphere |
| 2 | 0.5448 | 0.1711 | air | asphere |
| 3 | 1.0058 | 0.5523 | 1.63351 / 23.6 | element 2, asphere |
| 4 | -1.1456 | 0.1526 | air | asphere |
| 5 | -0.6296 | 0.3314 | 1.63351 / 23.6 | element 3, asphere |
| 6 | 0.6907 | 0.0463 | air | asphere |
| 7 | 0.5267 | 0.5523 | 1.53389 / 56 | element 4, asphere |
| 8 | -0.6194 | 0.2209 | air | asphere |
| 9 | infinity | 1.3256 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.2209 | air |  |
| 11 | 1.5596 | 0.4419 | 1.53114 / 55.4 | element 5, asphere |
| 12 | infinity | 0.0442 | air |  |
| 13 | infinity | 0.1547 | 1.52308 / 58.6 |  |
| 14 | infinity | -0.009512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -6.3938E-02 | 2.3839E-01 | -5.8788E-01 | 6.0119E-01 | 5.9172E-01 | 2.5187E-02 | -1.9905E+00 |
| 2 | -1 | 8.5279E-03 | -3.1322E-01 | -4.8217E-01 | 1.1343E+00 | 3.2947E-01 | 1.4836E+00 | -4.8478E-01 |
| 3 | -1 | 1.0235E-02 | 1.9898E-01 | 8.1627E-02 | -2.4791E+00 | 6.0253E+00 | 5.2586E+00 | -2.4802E+00 |
| 4 | -1 | 6.1623E-02 | 2.1759E+00 | 2.4852E-01 | -8.7297E+00 | 4.1127E+00 | 1.8852E+01 | 5.0873E+01 |
| 5 | -1 | -1.8151E-01 | 7.4362E+00 | -2.3854E+01 | 2.3027E+01 | 1.3546E+01 | -5.2929E+01 | -1.4324E+02 |
| 6 | -1 | -2.3105E-01 | -1.5997E+00 | -1.959E+00 | 6.1737E+00 | 1.739E+01 | -1.4302E+01 | -6.7493E+01 |
| 7 | -1 | -1.3755E-01 | -4.5652E+00 | 4.4826E+00 | 1.1065E+01 | -6.2771E+00 | -2.274E+01 | -2.4017E+01 |
| 8 | -1 | 2.9392E-02 | -4.0762E-01 | 7.6293E-01 | -8.2829E-01 | -8.2785E-01 | 8.2969E-01 | -1.3856E+00 |
| 11 | 2.3915 | 0 | -9.4994E-02 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.0675E+00 | 1.4862E+00 | 1.0985E+01 | -2.0291E+00 | -3.6873E+00 | -9.4957E+00 | -1.7928E+00 |
| 2 | -2.6282E+00 | -5.1535E+00 | 1.9965E+00 | 1.3015E+00 | -7.4513E+01 | -5.4841E+01 | 1.9019E+01 |
| 3 | -1.0119E+01 | -1.6278E+01 | -3.4557E+00 | -4.3146E+00 | 2.1336E+01 | 3.9074E+01 | -3.4298E+01 |
| 4 | 4.0578E+01 | -2.284E+02 | -1.0527E+03 | -9.7E+02 | 4.0555E+02 | 4.2193E+03 | 3.4181E+04 |
| 5 | 4.0429E+02 | 5.7222E+02 | 1.9152E+03 | -2.6061E+04 | -2.7748E+04 | 2.8293E+05 | -2.8766E+05 |
| 6 | -7.273E+01 | 3.4282E+01 | 2.6253E+02 | 4.7939E+02 | 1.2086E+03 | 2.6507E+03 | -9.8084E+03 |
| 7 | 2.4187E+01 | 8.9103E+01 | 8.8802E+01 | 6.8962E-01 | -6.3127E+01 | -5.2264E+02 | -8.5762E+02 |
| 8 | 1.5215E+01 | 1.2386E+01 | -2.3312E+01 | -7.5298E+01 | 2.5872E+01 | 1.1637E+01 | 2.2482E+02 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 1.4759E+00 | 8.7978E+00 | 1.062E+01 | -1.2186E+01 |
| 2 | 1.0904E+02 | 2.5688E+02 | 8.1201E+02 | -1.228E+03 |
| 3 | 1.4065E+02 | -5.1982E+02 | 3.8813E+02 | 8.4968E+01 |
| 4 | -8.0023E+03 | -9.3081E+04 | -4.4599E+04 | 1.3752E+05 |
| 5 | 7.4777E+04 | -2.4972E+05 | 4.1865E+05 | -5.5892E+05 |
| 6 | -2.4161E+04 | -2.3994E+04 | 2.0988E+05 | -1.7126E+05 |
| 7 | 1.377E+01 | 3.5733E+03 | -2.1751E+03 | 3.9176E+02 |
| 8 | 6.1472E+02 | 1.5481E+02 | -3.5649E+03 | 2.6095E+03 |
| 11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 0.609 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
