# Miniature camera lens, 6 elements, 4.639 mm, f/2

- lens: US10871630B2/embodiment-3
- source: US10871630B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.639
- f_number: 2
- half_field_deg: 37.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.639 mm at f/2, with a half field of
37.13 degrees.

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
- Half field: 37.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.38 | air | stop in the patent, stop |
| 2 | 2.283 | 0.249 | 1.2612 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.591 | 0.029 | air | 2 in the patent, asphere |
| 4 | 2.67 | 0.625 | 1.5813 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 9.351 | 0.224 | air | 4 in the patent, asphere |
| 6 | 4.014 | 0.267 | 1.6216 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.408 | 0.288 | air | 6 in the patent, asphere |
| 8 | 6.867 | 0.307 | 1.5045 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -12.22 | 0.687 | air | 8 in the patent, asphere |
| 10 | -4.339 | 0.26 | 1.71 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -12.972 | 0.238 | air | 10 in the patent, asphere |
| 12 | 1.496 | 0.997 | 1.5051 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.387409 | 0.601 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.596 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.83357 | -3.162172E-03 | 7.772566E-03 | -1.5301087E-02 | 1.4788715E-02 | -6.515165E-03 | 8.944767E-03 | 7.62E-04 |
| 3 | 8.8624 | -1.7815392E-02 | -4.0513107E-02 | 4.0060459E-02 | 9.900602E-03 | -1.3516152E-02 | 4.954335E-03 | -7.58143E-04 |
| 4 | 2.1989 | 2.1371698E-02 | -3.2507776E-02 | 6.526166E-03 | 3.2608994E-02 | -3.1012521E-02 | 2.29096E-04 | 3.236629E-03 |
| 5 | 0.96015 | -2.1898357E-02 | 2.9930424E-02 | -1.2949386E-01 | 6.9365591E-02 | 1.3768057E-02 | -1.2847467E-02 | -8.9207E-04 |
| 6 | -8.4881 | -1.4556774E-01 | -7.38353E-03 | -4.5867904E-02 | -3.7318394E-02 | 8.8444055E-02 | -3.0052862E-02 | 3.013774E-03 |
| 7 | -9.4908 | -2.5325022E-02 | 1.8288381E-02 | -1.5739663E-01 | 1.7398563E-01 | -1.3525213E-01 | 3.7976613E-02 | 5.019564E-03 |
| 8 | -160.52 | 3.565916E-03 | -2.6981527E-02 | 5.5670929E-02 | -6.4663115E-02 | -6.266414E-03 | 2.2986809E-02 | -9.487264E-03 |
| 9 | 54.061 | -2.0210132E-02 | -8.2321217E-02 | 1.2379187E-01 | -9.8095663E-02 | 4.1950437E-02 | -6.984909E-03 | 1.11E-04 |
| 10 | -26.1 | 1.4871597E-01 | -2.9004926E-01 | 3.9299704E-01 | -4.3970442E-01 | 3.0473982E-01 | -1.16E-01 | 1.79E-02 |
| 11 | -592.41 | -1.1179914E-01 | 2.1289335E-01 | -2.6549579E-01 | 1.7406184E-01 | -6.531265E-02 | 1.2630418E-02 | -1.02E-03 |
| 12 | -11.232 | -1.1179914E-01 | 3.0345172E-02 | -3.528525E-03 | -2.34097E-05 | 3.76135E-05 | 2.1181E-06 | -7.33E-07 |
| 13 | -5.8156 | -1.367919E-01 | 1.5851788E-02 | -2.675886E-03 | 1.84E-04 | 3.09E-06 | -6.43E-07 | -1.39E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.639 | mm | 0.0186 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.13 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 1.97638): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
