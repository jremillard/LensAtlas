# Camera lens, 6 elements, 15.004 mm, f/1.6

- lens: US12411309B2/embodiment-3
- source: US12411309B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.004
- f_number: 1.6
- half_field_deg: 16.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens including six
lenses of −++−+− refractive powers". It has 6 elements and 4 aspheric surfaces. The focal length is
15.004 mm at f/1.6, with a half field of 16.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.611 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 10.611 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -10.611 | air | printed place of the stop |
| 2 | 41.985 | 4 | 1.8017 / 40.63 | 1 in the patent, element 1, asphere |
| 3 | 28.089 | 5.621 | air | 2 in the patent, asphere |
| 4 | 12.817 | 2.282 | 1.6204 / 60.37 | 3 in the patent, element 2 |
| 5 | -32.853 | 0.05 | air | 4 in the patent |
| 6 | 9.888 | 1.811 | 1.6204 / 60.37 | 5 in the patent, element 3 |
| 7 | 200 | 0.002 | air | 6 in the patent |
| 8 | 200 | 3.103 | 1.7552 / 27.55 | 7 in the patent, element 4 |
| 9 | 5.776 | 0.251 | air | 8 in the patent |
| 10 | 6.55 | 2.684 | 1.7995 / 42.25 | 9 in the patent, element 5 |
| 11 | 9.891 | 1.767 | air | 10 in the patent |
| 12 | -16.098 | 4 | 1.5806 / 60.08 | 11 in the patent, element 6, asphere |
| 13 | -480 | 0.2 | air | 12 in the patent, asphere |
| 14 | infinity | 0.4 | 1.5233 / 54.52 | 13 in the patent |
| 15 | infinity | 1 | air | 14 in the patent |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.129 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 8.2978 | -2.1422E-04 | -2.7935E-07 | 2.1609E-08 | -5.8891E-10 | 1.4327E-11 | -1.4697E-13 | 5.8811E-16 |
| 3 | 3.5679 | -2.2265E-04 | 1.0342E-06 | 4.0963E-09 | 8.8149E-10 | -4.9414E-11 | 1.4867E-12 | -2.0991E-14 |
| 12 | 6.0394 | -2.146E-03 | 3.8383E-05 | -2.1124E-05 | 6.2143E-06 | -1.3309E-06 | 1.8574E-07 | -1.5374E-08 |
| 13 | 42.268 | -1.4614E-03 | -6.0096E-05 | 3.2606E-05 | -7.0854E-06 | 9.3256E-07 | -7.4808E-08 | 3.5748E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.9919E-18 | 0 |
| 3 | 9.792E-17 | 1.7569E-19 |
| 12 | 6.8542E-10 | -1.28E-11 |
| 13 | -9.2939E-11 | 1.0034E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.004 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -119.838 | mm | 0.959 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.098 | mm | 0.121 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.647 | mm | 0.133 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.87 | mm | 0.063 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.773 | mm | 0.142 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -28.678 | mm | 0.229 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.94 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element1` (calculated -121.41): patent prints -119.838, but its own radii,
  thickness and nd give -121.41 (weak meniscus).
- Corrected on 2026-12-30: the stop is 6.611 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 10.611 leads there.
