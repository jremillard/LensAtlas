# Wide-angle lens, 5 elements, 0.916 mm, f/2.05

- lens: US12313823B2/embodiment-2
- source: US12313823B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.916
- f_number: 2.05
- half_field_deg: 97.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 6 aspheric surfaces. The focal length is 0.916 mm at f/2.05, with a half field of 97.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.162 behind surface 7, as printed in the patent. The patent counts it from the front of the
  first lens: 7.432 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.432 | air | printed place of the stop |
| 2 | 9.402 | 1 | 1.8557 / 41.94 | 1 in the patent, element 1 |
| 3 | 2.799 | 2.06 | air | 2 in the patent |
| 4 | -10.92 | 0.7 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 1.213 | 1.5 | air | 4 in the patent, asphere |
| 6 | 2.526 | 2.01 | 1.7913 / 24.6 | 5 in the patent, element 3 |
| 7 | -35.06 | 0.06 | air | 6 in the patent |
| 8 | 1.958 | 0.7 | 1.6613 / 76.27 | 7 in the patent, element 4, asphere |
| 9 | 0.771 | 0 | air | 8 in the patent, asphere |
| 10 | 0.771 | 1.417 | 1.544 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -2.307 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.4 | 1.5233 / 54.52 | 11 in the patent |
| 13 | infinity | 0.3 | air | 12 in the patent |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.404 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -5.3385 | 2.5335E-02 | -7.0095E-03 | 3.2252E-04 | 2.363E-04 | -5.9518E-05 | 6.0128E-06 | -2.3539E-07 |
| 5 | -4.4212 | 2.9664E-01 | -2.4729E-01 | 2.4551E-01 | -1.8543E-01 | 8.2815E-02 | -1.8832E-02 | 1.6342E-03 |
| 8 | -1.0122 | -1.3115E-02 | 3.5738E-02 | -1.3924E-01 | 2.0801E-01 | -1.5125E-01 | 5.7395E-02 | -8.3677E-03 |
| 9 | -0.69839 | 1.1546E-01 | -3.2478E-01 | 5.9919E-01 | -8.9274E-01 | 9.6251E-01 | -6.0045E-01 | 1.352E-01 |
| 10 | -0.69839 | 1.1546E-01 | -3.2478E-01 | 5.9919E-01 | -8.9274E-01 | 9.6251E-01 | -6.0045E-01 | 1.352E-01 |
| 11 | -1.9614 | 4.8855E-02 | -5.0578E-02 | 1.5968E-01 | -1.8588E-01 | 1.0371E-01 | -2.8589E-02 | 3.1232E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.916 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.988 | mm | 0.0399 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.961 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.028 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.497 | mm | 0.02 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.265 | mm | 0.0101 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.92 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.162 behind surface 7; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 7.432 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 9.3 micrometers (rms radius); before, the light did
  not get through.
