# Wide-angle lens, 5 elements, 3.039 mm, f/1.6

- lens: US9557533B2/embodiment-3
- source: US9557533B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.039
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.039 mm at
f/1.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02803 | 0.464828 | 1.565 / 54.5 | element 1, asphere |
| 2 | 4.44285 | 0.123236 | air | asphere |
| 3 | infinity | 0.186532 | air | stop |
| 4 | -18.5739 | 0.423057 | 1.565 / 58 | element 2, asphere |
| 5 | -3.36604 | 0.207704 | air | asphere |
| 6 | -3.55383 | 0.199999 | 1.65 / 21.4 | element 3, asphere |
| 7 | -5.15647 | 0.074405 | air | asphere |
| 8 | -3.08963 | 1.688894 | 1.565 / 58 | element 4, asphere |
| 9 | -1.07539 | 0.049998 | air | asphere |
| 10 | 1.94414 | 0.635087 | 1.607 / 26.6 | element 5, asphere |
| 11 | 0.76796 | 0.8 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.195104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.347656 | 1.91647E-04 | 3.08261E-02 | -3.97921E-02 | 2.22305E-02 | 5.60898E-03 | -9.67948E-03 |
| 2 | 0.12151 | 1.32169E-02 | -1.81899E-02 | 1.99944E-02 | -1.69557E-02 | -1.64415E-02 | 9.62832E-03 |
| 4 | 26.679305 | -7.04228E-02 | 2.12716E-02 | -1.30491E-01 | 1.72171E-01 | -1.48472E-01 | 2.53247E-02 |
| 5 | 6.792224 | -6.30653E-02 | 1.33734E-02 | -2.82596E-02 | -6.33444E-03 | 2.28911E-02 | -2.35985E-02 |
| 6 | 4.146479 | -1.16806E-01 | 5.53498E-02 | -8.99664E-02 | -3.54104E-02 | 7.45034E-02 | -5.93876E-02 |
| 7 | -7.627328 | -2.56619E-02 | 1.01218E-02 | -1.88653E-02 | -3.92064E-03 | 5.05208E-03 | -1.04671E-04 |
| 8 | -20.405878 | -3.13801E-02 | -5.44548E-03 | 9.57002E-03 | 2.73762E-03 | -2.28461E-03 | 3.21241E-04 |
| 9 | -0.717901 | 8.66306E-02 | -2.07924E-02 | 2.35401E-03 | 7.74047E-05 | 2.2812E-05 | 5.488E-05 |
| 10 | -26.633811 | -7.17233E-02 | 1.66911E-02 | -4.7221E-04 | -1.82632E-03 | 5.84228E-04 | -5.89154E-05 |
| 11 | -4.272145 | -4.5621E-02 | 1.24389E-02 | -2.09515E-03 | 1.69218E-04 | -5.1513E-06 | -5.16437E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03861 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.15335 | mm | 0.0492 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.18111 | mm | 0.0574 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.352 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.23304 | mm | 0.0179 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.61221 | mm | 0.0209 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element3` (calculated -18.5009): element focal lengths are computed at the
  555 nm reference wavelength while the listed index/Abbe look like d-line values; the
  high-dispersion element differs by about 1%.
