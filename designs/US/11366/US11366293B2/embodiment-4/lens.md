# Wide-angle lens, 4 elements, 1.213 mm, f/2.2

- lens: US11366293B2/embodiment-4
- source: US11366293B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.213
- f_number: 2.2
- half_field_deg: 51.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.213 mm at f/2.2, with a half field of 51.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.102 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.37 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.37 | air | printed place of the stop |
| 2 | 2.961 | 0.268 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 0.991 | 0.14 | air | 2 in the patent, asphere |
| 4 | 6.861 | 0.956 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 1.114 | 0.068 | air | 4 in the patent, asphere |
| 6 | 0.443 | 0.82 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.737 | 0.237 | air | 6 in the patent, asphere |
| 8 | -0.338 | 0.337 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -0.571 | 0.381 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.177 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -99 | 1.5206E+00 | -5.8205E+00 | 3.7849E+01 | -1.8708E+02 | 5.8982E+02 | -9.9361E+02 | 6.4797E+02 |
| 3 | 6.8804 | 1.7396E+00 | -3.0387E+01 | 1.0505E+03 | -2.4167E+04 | 3.1384E+05 | -2.1288E+06 | 5.685E+06 |
| 4 | -5.0214 | 2.7039E-01 | 4.7739E+00 | -1.0447E+02 | 1.32E+03 | -8.5934E+03 | 2.6701E+04 | -3.1125E+04 |
| 5 | -50.552 | -3.1638E+00 | 1.1461E+01 | -4.1827E+01 | 9.9336E+01 | -1.3183E+02 | 7.0136E+01 | 4.8319E+00 |
| 6 | -5.0783 | 1.4547E-01 | -9.0154E-01 | 3.1679E+00 | -1.0983E+01 | 2.0843E+01 | -1.9362E+01 | 6.5493E+00 |
| 7 | -1.1647 | 1.4656E+00 | -4.2493E+00 | 1.0986E+01 | -2.8006E+01 | 4.6586E+01 | -4.0902E+01 | 1.4441E+01 |
| 8 | -1.9989 | -1.144E+00 | 1.0354E+01 | -3.4991E+01 | 6.5362E+01 | -7.2206E+01 | 4.3969E+01 | -1.1201E+01 |
| 9 | -3.7566 | -1.3033E+00 | 6.897E+00 | -1.287E+01 | 1.26E+01 | -6.8766E+00 | 1.9494E+00 | -2.1767E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.213 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.4 deg | 1.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.102 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.37 leads there.
