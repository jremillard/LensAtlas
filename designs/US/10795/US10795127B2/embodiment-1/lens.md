# Miniature camera lens, 6 elements, 4.282 mm, f/2

- lens: US10795127B2/embodiment-1
- source: US10795127B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.282
- f_number: 2
- half_field_deg: 39.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.282 mm at f/2, with a half field of
39.36 degrees.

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
- Half field: 39.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop in the patent, stop |
| 2 | 2.107 | 0.393 | 1.5988 / 38 | 1 in the patent, element 1, asphere |
| 3 | 4.253 | 0.039 | air | 2 in the patent, asphere |
| 4 | 4.5 | 0.62 | 1.5534 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 14.595 | 0.033 | air | 4 in the patent, asphere |
| 6 | 4.898 | 0.247 | 1.7083 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.543 | 0.221 | air | 6 in the patent, asphere |
| 8 | 7.278 | 0.508 | 1.71 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -28.826 | 0.435 | air | 8 in the patent, asphere |
| 10 | -3.988 | 0.379 | 1.6417 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -8.582 | 0.259 | air | 10 in the patent, asphere |
| 12 | 1.693 | 1.01 | 1.5431 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.448 | 0.504 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.497 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18948 | -1.0452711E-02 | -4.139775E-03 | -1.6864371E-02 | 1.3809348E-02 | -8.451463E-03 | 5.369733E-03 | -1.477426E-03 |
| 3 | 9.021 | -1.5600484E-02 | -4.8290487E-02 | 3.3457095E-02 | 3.928235E-03 | -1.2530537E-02 | 4.917379E-03 | -1.503653E-03 |
| 4 | 3.0592 | 2.0529757E-02 | -3.1191894E-02 | 1.1506623E-02 | 4.1660785E-02 | -2.7647099E-02 | -1.906206E-03 | 9.38531E-04 |
| 5 | -616.32 | -3.2970299E-02 | 1.4615214E-02 | -1.3583345E-01 | 7.0488488E-02 | 1.5314832E-02 | -1.3355326E-02 | 9.29013E-04 |
| 6 | -2.1839 | -1.2952649E-01 | -1.133739E-03 | -3.9387831E-02 | -3.3678722E-02 | 8.7018539E-02 | -3.1276113E-02 | 1.717185E-03 |
| 7 | -9.488 | -2.7876649E-02 | 3.514033E-02 | -1.2746196E-01 | 1.987427E-01 | -1.2964667E-01 | 3.1934099E-02 | 2.75883E-04 |
| 8 | -112.93 | -2.442618E-03 | -1.5534821E-02 | 6.6590672E-02 | -5.639501E-02 | -2.024368E-03 | 2.5058277E-02 | -9.38845E-03 |
| 9 | -1294.5 | -2.726803E-03 | -7.6634796E-02 | 1.2542749E-01 | -9.7072478E-02 | 4.2292054E-02 | -6.646668E-03 | -2.34832E-04 |
| 10 | -57.156 | 1.428158E-01 | -2.9134016E-01 | 3.9322118E-01 | -4.3874517E-01 | 3.0509686E-01 | -1.1591036E-01 | 1.802542E-02 |
| 11 | -809.5 | -8.4869473E-02 | 2.0086002E-01 | -2.624922E-01 | 1.7474201E-01 | -6.5125265E-02 | 1.27E-02 | -9.97E-04 |
| 12 | -6.8328 | -8.4869473E-02 | 2.8126036E-02 | -3.567255E-03 | 4.28012E-05 | 5.15E-05 | 3.44E-06 | -1.21E-06 |
| 13 | -3.722 | -1.2649922E-01 | 1.7291078E-02 | -2.705035E-03 | 1.76784E-04 | 2.51E-06 | -6.46E-07 | 1.65E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.282 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.36 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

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
