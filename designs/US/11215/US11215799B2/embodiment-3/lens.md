# Miniature camera lens, 6 elements, 3.849 mm, f/2.02

- lens: US11215799B2/embodiment-3
- source: US11215799B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.849
- f_number: 2.02
- half_field_deg: 40.06
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.849 mm at f/2.02, with a half field
of 40.06 degrees.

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
- Half field: 40.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 1.779 | 0.27 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.327 | 0.1 | air | 2 in the patent, asphere |
| 4 | 3.46 | 0.631 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.523 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.532 | 0.225 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.812 | 0.496 | air | 6 in the patent, asphere |
| 8 | 19.46 | 0.371 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.228 | 0.324 | air | 8 in the patent, asphere |
| 10 | 5.979 | 0.657 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.267 | 0.237 | air | 10 in the patent, asphere |
| 12 | -2.685 | 0.516 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.651 | 0.732 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1923 | 6.7835E-03 | -3.005E-02 | -8.1239E-03 | -2.0509E-02 | -1.2662E-02 | 2.7719E-02 | -1.0047E-02 |
| 3 | -0.21703 | 1.0615E-02 | -2.4331E-02 | -4.504E-02 | -9.8721E-03 | 1.3424E-02 | 1.015E-02 | -5.4652E-03 |
| 4 | 1.5349 | 2.0613E-02 | 3.6699E-04 | -1.3548E-02 | 1.2436E-03 | 6.6764E-03 | 3.4811E-03 | -3.9485E-03 |
| 5 | -82.269 | -5.196E-02 | -1.484E-03 | 1.2431E-02 | -4.0601E-03 | 2.2105E-03 | -1.5351E-03 | -7.7345E-04 |
| 6 | 0 | -6.6051E-02 | -6.5868E-03 | 4.6441E-03 | 1.7644E-04 | 7.6556E-04 | 5.6333E-03 | -3.4179E-03 |
| 7 | -8.1289 | 3.9341E-02 | -3.3148E-03 | -1.9964E-02 | 1.5847E-02 | 1.1296E-02 | -1.2639E-02 | 4.8325E-03 |
| 8 | 0 | -1.3193E-01 | 5.3123E-02 | 6.79E-03 | -1.8193E-02 | -2.6708E-04 | 1.007E-02 | -5.0243E-03 |
| 9 | 0 | -1.8892E-01 | 6.9823E-02 | -1.6209E-02 | 3.8802E-04 | 2.2584E-03 | 4.0085E-04 | -4.3419E-04 |
| 10 | 0 | -8.7181E-02 | 1.7853E-04 | 3.9033E-03 | 1.105E-04 | -1.5847E-05 | 2.2134E-05 | -1.489E-05 |
| 11 | -4.4305 | -2.4487E-02 | 1.4592E-02 | -6.612E-04 | -2.1098E-04 | -3.2817E-05 | 1.4206E-06 | 6.9072E-07 |
| 12 | 0 | 7.7388E-03 | 4.0493E-03 | 1.8904E-04 | -2.9478E-05 | -8.1093E-06 | -8.7097E-07 | 2.7021E-07 |
| 13 | -10.895 | -2.72E-02 | 4.1548E-03 | -5.3713E-04 | 2.0745E-05 | 9.2638E-07 | -2.1197E-07 | 1.4942E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.849 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.065 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
