# Wide-angle lens, 6 elements, 1.95 mm, f/2.4

- lens: US11966016B2/embodiment-3
- source: US11966016B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.4
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.95 mm at f/2.4, with a half field of 59.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.554 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.785 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.785 | air | printed place of the stop |
| 2 | -6.397 | 0.231 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.243 | 0.532 | air | 2 in the patent, asphere |
| 4 | 2.593 | 0.735 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.969 | 0.02 | air | 4 in the patent, asphere |
| 6 | 4.824 | 0.222 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 1.597 | 0.248 | air | 6 in the patent, asphere |
| 8 | -3.005 | 0.58 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.539 | 0.183 | air | 8 in the patent, asphere |
| 10 | -13.353 | 0.528 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.448 | 0.16 | air | 10 in the patent, asphere |
| 12 | 4.002 | 0.343 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | 0.785 | 0.312 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.214 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 32.174 | 6.6868E-01 | -1.0124E+00 | 1.4857E+00 | -1.6382E+00 | 1.0173E+00 | -3.2758E-01 | 5.3445E-02 |
| 3 | -16.683 | 9.6979E-01 | -6.7138E-01 | -5.2473E-01 | 8.8075E+00 | -2.2604E+01 | 1.8569E+01 | -2.4306E+00 |
| 4 | -6.0619 | 5.1724E-02 | 4.3723E-01 | -1.34E+01 | 1.2977E+02 | -7.4409E+02 | 2.2131E+03 | -2.7206E+03 |
| 5 | -10.78 | -1.296E+00 | 4.852E+00 | -1.7576E+01 | 3.4919E+01 | -3.2692E+01 | -1.3304E+00 | 1.4893E+01 |
| 6 | 34.898 | -4.899E-01 | -6.3153E-01 | 7.2008E+00 | -3.9906E+01 | 1.0434E+02 | -1.3859E+02 | 7.8437E+01 |
| 7 | -17.037 | 9.2637E-02 | -1.449E+00 | 6.621E+00 | -1.9062E+01 | 3.2075E+01 | -2.9286E+01 | 1.1432E+01 |
| 8 | 7.4282 | 4.4623E-01 | -1.0299E+00 | 1.7587E+00 | 1.7615E-01 | -4.4777E+00 | 5.5175E+00 | -2.2469E+00 |
| 9 | -4.3594 | 4.1686E-01 | -2.2976E+00 | 5.1781E+00 | -7.7536E+00 | 7.8029E+00 | -4.3349E+00 | 9.5482E-01 |
| 10 | 83.434 | 7.6855E-01 | -2.7459E+00 | 5.1048E+00 | -6.6101E+00 | 5.4552E+00 | -2.492E+00 | 4.7242E-01 |
| 11 | -1.3579 | 1.0908E+00 | -2.9763E+00 | 4.7191E+00 | -4.668E+00 | 2.7469E+00 | -8.8064E-01 | 1.1833E-01 |
| 12 | -0.15542 | 1.8957E-02 | -1.9885E+00 | 3.9478E+00 | -3.7996E+00 | 1.9282E+00 | -4.8546E-01 | 4.7067E-02 |
| 13 | -1.9471 | -6.5074E-01 | 6.7055E-01 | -4.3222E-01 | 1.7661E-01 | -4.467E-02 | 6.2982E-03 | -3.7334E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.9 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (no ray gets through): model chief ray fails near the edge (about 55-60
  deg); image height at 50-55 deg is consistent with IH 2.297.
- Corrected on 2026-12-30: the stop is 0.554 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.785 leads there. At half to two thirds of the field the
  light spot is now 1.8 micrometers (rms radius); before, it was 93.
