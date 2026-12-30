# Wide-angle lens, 4 elements, 1.049 mm, f/2.2

- lens: US11366293B2/embodiment-1
- source: US11366293B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.049
- f_number: 2.2
- half_field_deg: 51.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.049 mm at f/2.2, with a half field of 51.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.206 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.429 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.429 | air | printed place of the stop |
| 2 | 2.942 | 0.223 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 0.898 | 0.219 | air | 2 in the patent, asphere |
| 4 | 6.204 | 0.904 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 1.227 | 0.072 | air | 4 in the patent, asphere |
| 6 | 0.463 | 0.952 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.606 | 0.172 | air | 6 in the patent, asphere |
| 8 | -0.308 | 0.298 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -0.489 | 0.191 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.379 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 13.463 | 1.6614E+00 | -6.197E+00 | 3.8458E+01 | -1.8366E+02 | 5.946E+02 | -9.9973E+02 | 6.0367E+02 |
| 3 | 4.463 | 2.4259E+00 | -2.4024E+01 | 1.025E+03 | -2.4528E+04 | 3.1392E+05 | -2.0956E+06 | 6.0667E+06 |
| 4 | -167.14 | 2.1874E-01 | 5.7987E+00 | -1.0237E+02 | 1.2639E+03 | -9.3186E+03 | 2.3028E+04 | -3.0467E+03 |
| 5 | -95.748 | -3.1332E+00 | 1.1688E+01 | -4.1794E+01 | 9.9136E+01 | -1.3206E+02 | 7.0335E+01 | 6.3024E+00 |
| 6 | -6.2768 | 5.8158E-02 | -8.1868E-01 | 3.3175E+00 | -1.0898E+01 | 2.0808E+01 | -1.949E+01 | 6.4154E+00 |
| 7 | -1.1497 | 1.4686E+00 | -4.2281E+00 | 1.1008E+01 | -2.7988E+01 | 4.6604E+01 | -4.0885E+01 | 1.4449E+01 |
| 8 | -2.0876 | -1.1647E+00 | 1.0324E+01 | -3.5015E+01 | 6.5347E+01 | -7.2213E+01 | 4.3972E+01 | -1.1184E+01 |
| 9 | -3.6064 | -1.2976E+00 | 6.8932E+00 | -1.2875E+01 | 1.2599E+01 | -6.8734E+00 | 1.9542E+00 | -2.1381E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.6717E+01 | 6.5264E+02 |
| 3 | 1.4377E+06 | -3.2156E+07 |
| 4 | 1.1048E+06 | 1.934E+07 |
| 5 | 4.0469E+00 | 8.4498E+00 |
| 6 | 1.2094E-02 | 3.8235E-01 |
| 7 | -1.3932E-02 | -5.2195E-02 |
| 8 | 3.6173E-02 | 5.998E-02 |
| 9 | 1.5127E-03 | -1.2645E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.049 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.2 deg | 1.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.206 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.429 leads there.
