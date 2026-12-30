# Camera lens, 6 elements, 15.128 mm, f/1.6

- lens: US12411309B2/embodiment-2
- source: US12411309B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.128
- f_number: 1.6
- half_field_deg: 16.91
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens including six
lenses of −++−+− refractive powers". It has 6 elements and 4 aspheric surfaces. The focal length is
15.128 mm at f/1.6, with a half field of 16.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.611 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 9.076 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -9.076 | air | printed place of the stop |
| 2 | 17.051 | 2.465 | 1.8017 / 40.63 | 1 in the patent, element 1, asphere |
| 3 | 10.937 | 6.744 | air | 2 in the patent, asphere |
| 4 | -200 | 2.465 | 1.6204 / 60.37 | 3 in the patent, element 2 |
| 5 | -11.417 | 0.029 | air | 4 in the patent |
| 6 | 11.552 | 4 | 1.6204 / 60.37 | 5 in the patent, element 3 |
| 7 | -45.674 | 0.002 | air | 6 in the patent |
| 8 | -45.674 | 0.841 | 1.7552 / 27.55 | 7 in the patent, element 4 |
| 9 | 10.296 | 0.579 | air | 8 in the patent |
| 10 | 15.083 | 1.99 | 1.7995 / 42.25 | 9 in the patent, element 5 |
| 11 | 800 | 7.42 | air | 10 in the patent |
| 12 | -7.5 | 0.992 | 1.5806 / 60.08 | 11 in the patent, element 6, asphere |
| 13 | -15.2 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.5 | 1.5233 / 54.52 | 13 in the patent |
| 15 | infinity | 0.8 | air | 14 in the patent |
| 16 | infinity | 0.5 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.104 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.0893 | -2.3688E-04 | -4.2406E-06 | 4.6263E-08 | -3.5705E-09 | 1.8138E-10 | -4.9541E-12 | 6.2628E-14 |
| 3 | 2.2397 | -5.323E-04 | -5.0214E-06 | -7.715E-07 | 1.1344E-07 | -1.0571E-08 | 5.955E-10 | -2.0308E-11 |
| 12 | -8.7189 | 3.1136E-03 | -2.9717E-04 | 3.5119E-05 | -3.3458E-06 | 2.1717E-07 | -9.2722E-09 | 2.5189E-10 |
| 13 | -199 | 6.7294E-04 | 7.4657E-04 | -1.7164E-04 | 2.4976E-05 | -2.4096E-06 | 1.5259E-07 | -6.0625E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.5233E-16 | 0 |
| 3 | 3.8241E-13 | -3.0984E-15 |
| 12 | -3.9478E-12 | 2.6939E-14 |
| 13 | 1.3642E-10 | -1.3144E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.128 | mm | 0.0605 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -46.154 | mm | 0.369 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.351 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.217 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.97 | mm | 0.0878 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.11 | mm | 0.153 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -26.675 | mm | 0.213 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.905 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 6.611 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 9.076 leads there. At half to two thirds of the field the
  light spot is now 2.5 micrometers (rms radius); before, it was 315.
