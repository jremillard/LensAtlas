# Miniature camera lens, 6 elements, 4.062 mm, f/1.9

- lens: US10775590B2/embodiment-2
- source: US10775590B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.062
- f_number: 1.9
- half_field_deg: 40.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.062 mm at f/1.9, with a half field of
40.84 degrees.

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
- Half field: 40.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop in the patent, stop |
| 2 | 2.219 | 0.227 | 1.4693 / 38 | 1 in the patent, element 1, asphere |
| 3 | 2.463 | 0.039 | air | 2 in the patent, asphere |
| 4 | 3.145 | 0.448 | 1.7449 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 13.866 | 0.047 | air | 4 in the patent, asphere |
| 6 | 4.966 | 0.534 | 2.0373 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.748 | 0.228 | air | 6 in the patent, asphere |
| 8 | 7.97 | 0.532 | 1.6002 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -7.282 | 0.413 | air | 8 in the patent, asphere |
| 10 | -4.77 | 0.276 | 1.6198 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -15.747 | 0.313 | air | 10 in the patent, asphere |
| 12 | 1.117 | 0.858 | 1.4803 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.060546 | 0.592 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.595 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11542 | 3.333022E-03 | 4.893268E-03 | -1.7482763E-02 | 1.1422419E-02 | -8.999381E-03 | 3.288848E-03 | -2.2E-03 |
| 3 | 2.1005 | -3.7360588E-02 | -6.0056774E-02 | 4.4794241E-02 | 9.209554E-03 | -1.3123395E-02 | 2.091267E-03 | -2.441226E-03 |
| 4 | 0.61532 | 7.326644E-03 | -3.6726512E-02 | 1.38087E-03 | 3.9977877E-02 | -2.3894156E-02 | -3.7807E-05 | 2.613367E-03 |
| 5 | -7.5472 | -9.548686E-03 | 2.2003844E-02 | -1.2822004E-01 | 7.4963264E-02 | 1.6172934E-02 | -1.3906741E-02 | 1.51E-03 |
| 6 | 13.963 | -8.2174101E-02 | 1.16586E-03 | -4.3824001E-02 | -3.2730346E-02 | 9.019638E-02 | -3.0651887E-02 | -1.879308E-03 |
| 7 | -5.9109 | -1.2197025E-02 | 2.4231771E-02 | -1.3934553E-01 | 2.0005369E-01 | -1.2655946E-01 | 3.4404573E-02 | -2.830929E-03 |
| 8 | 35.132 | -1.4281792E-02 | -2.2160186E-02 | 6.9147803E-02 | -5.7729485E-02 | 2.1807E-05 | 2.7392102E-02 | -1.18E-02 |
| 9 | 24.02 | -2.6645798E-02 | -6.9163055E-02 | 1.3173748E-01 | -9.5566839E-02 | 4.2284023E-02 | -7.045866E-03 | -1.33E-04 |
| 10 | -65.23 | 1.2597569E-01 | -2.8589218E-01 | 3.9130267E-01 | -4.3904774E-01 | 3.0499899E-01 | -1.16E-01 | 1.8042562E-02 |
| 11 | -3325.7 | -8.6048033E-02 | 2.0213072E-01 | -2.6394389E-01 | 1.7499461E-01 | -6.505056E-02 | 1.2672044E-02 | -1E-03 |
| 12 | -5.0349 | -8.6048033E-02 | 2.8911475E-02 | -3.597751E-03 | 1.90411E-05 | 4.30488E-05 | 2.51872E-06 | -9.07E-07 |
| 13 | -4.2157 | -1.2255432E-01 | 1.6839193E-02 | -2.725017E-03 | 1.84E-04 | 3.16E-06 | -7.09E-07 | -1.48E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.062 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.845 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
