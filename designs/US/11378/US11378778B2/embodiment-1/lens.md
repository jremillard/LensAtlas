# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11378778B2/embodiment-1
- source: US11378778B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop in the patent, stop |
| 2 | 1.748 | 0.458 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 4.326 | 0.067 | air | 2 in the patent, asphere |
| 4 | 2.914 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.742 | 0.329 | air | 4 in the patent, asphere |
| 6 | -6.434 | 0.602 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -2.898 | 0.06 | air | 6 in the patent, asphere |
| 8 | 10.624 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 3.348 | 0.337 | air | 8 in the patent, asphere |
| 10 | -11.706 | 0.794 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.158 | 0.384 | air | 10 in the patent, asphere |
| 12 | -34.022 | 0.459 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.199 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.186 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.67411 | -7.4597E-03 | 3.0058E-02 | -3.9005E-02 | 2.5529E-02 | 0 | 0 | 0 |
| 3 | -3.2096 | -5.1378E-02 | 1.3422E-04 | 7.5058E-02 | -8.3114E-02 | 3.4701E-02 | 0 | 0 |
| 4 | 4.0637 | -1.4754E-01 | 4.067E-02 | -1.4339E-01 | 2.4481E-01 | -1.2836E-01 | 6.3292E-03 | 0 |
| 5 | 1.3632 | -5.3118E-02 | -9.3816E-02 | 1.9573E-01 | -2.2588E-01 | 1.6313E-01 | 0 | 0 |
| 6 | -36.549 | -1.1677E-02 | -2.2779E-01 | 4.3352E-01 | -6.3371E-01 | 3.7227E-01 | 0 | 0 |
| 7 | -0.89038 | -9.754E-02 | 3.419E-02 | -1.5421E-01 | 9.3304E-02 | 0 | 0 | 0 |
| 8 | -90 | -3.8805E-01 | 3.7913E-01 | -5.2169E-01 | 2.7841E-01 | -2.8837E-02 | 0 | 0 |
| 9 | -29.662 | -2.5586E-01 | 2.8081E-01 | -3.2942E-01 | 2.2978E-01 | -9.5528E-02 | 1.925E-02 | 0 |
| 10 | 41.795 | -6.2594E-02 | 1.1091E-02 | 4.1072E-02 | -4.2622E-02 | 1.6079E-02 | -2.0497E-03 | 0 |
| 11 | -5.0901 | -2.0655E-01 | 2.1908E-01 | -2.089E-01 | 1.3956E-01 | -5.0679E-02 | 9.2095E-03 | -6.6534E-04 |
| 12 | 90 | -1.4043E-01 | 5.6431E-02 | -1.4435E-02 | 3.6711E-03 | -7.0706E-04 | 7.5053E-05 | -3.2293E-06 |
| 13 | -5.2468 | -7.5331E-02 | 3.2592E-02 | -1.0447E-02 | 2.1771E-03 | -2.7467E-04 | 1.8938E-05 | -5.4456E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.00751): the printed height may be that of the image sensor,
  or a rounded field angle.
