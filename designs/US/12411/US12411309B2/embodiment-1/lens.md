# Camera lens, 6 elements, 15.378 mm, f/1.6

- lens: US12411309B2/embodiment-1
- source: US12411309B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.378
- f_number: 1.6
- half_field_deg: 17.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens including six
lenses of −++−+− refractive powers". It has 6 elements and 4 aspheric surfaces. The focal length is
15.378 mm at f/1.6, with a half field of 17.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.331 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 11.331 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -11.331 | air | printed place of the stop |
| 2 | 32.916 | 4 | 1.8017 / 40.63 | 1 in the patent, element 1, asphere |
| 3 | 20.326 | 7.381 | air | 2 in the patent, asphere |
| 4 | 20 | 4 | 1.6204 / 60.37 | 3 in the patent, element 2 |
| 5 | -20 | 0.07 | air | 4 in the patent |
| 6 | 9.966 | 3.479 | 1.6204 / 60.37 | 5 in the patent, element 3 |
| 7 | -63.805 | 0 | air | 6 in the patent |
| 8 | -63.805 | 3.286 | 1.7552 / 27.55 | 7 in the patent, element 4 |
| 9 | 7.08 | 1.157 | air | 8 in the patent |
| 10 | 11.797 | 2.06 | 1.7995 / 42.25 | 9 in the patent, element 5 |
| 11 | 28.359 | 2.489 | air | 10 in the patent |
| 12 | -11.067 | 1.2 | 1.5806 / 60.08 | 11 in the patent, element 6, asphere |
| 13 | -61.773 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.5 | 1.5233 / 54.52 | 13 in the patent |
| 15 | infinity | 0.9 | air | 14 in the patent |
| 16 | infinity | 0.5 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.3 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 15.535 | -1.5916E-04 | -1.165E-06 | 7.0513E-08 | -3.9764E-09 | 1.2477E-10 | -2.3456E-12 | 2.3156E-14 |
| 3 | 5.5114 | -1.4318E-04 | -2.5156E-06 | 3.4268E-07 | -2.6001E-08 | 1.1316E-09 | -2.722E-11 | 2.7022E-13 |
| 12 | 4.3009 | -2.8584E-03 | 9.23E-05 | 3.3162E-06 | -1.8944E-06 | 3.1786E-07 | -3.0783E-08 | 1.7802E-09 |
| 13 | 140.51 | -3.1288E-03 | 6.3162E-05 | 1.3332E-05 | -3.4145E-06 | 4.29E-07 | -3.2315E-08 | 1.4577E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -9.4202E-17 | 0 |
| 3 | 1.1422E-15 | -3.1389E-17 |
| 12 | -5.6882E-11 | 7.8442E-13 |
| 13 | -3.6217E-11 | 3.8169E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.378 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -76.834 | mm | 0.615 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.702 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.099 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.21 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.818 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.342 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.19 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 7.331 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 11.331 leads there. At half to two thirds of the field
  the light spot is now 2.4 micrometers (rms radius); before, it was 9.9.
