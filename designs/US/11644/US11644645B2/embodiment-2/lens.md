# Wide-angle lens, 4 elements, 1.422 mm, f/2.2

- lens: US11644645B2/embodiment-2
- source: US11644645B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.422
- f_number: 2.2
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
4 elements and 8 aspheric surfaces. The focal length is 1.422 mm at f/2.2, with a half field of 57.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.348 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.668 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.668 | air | printed place of the stop |
| 2 | -4.759 | 0.32 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.372 | 0.328 | air | 2 in the patent, asphere |
| 4 | 2.64 | 1.028 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 5.273 | 0.069 | air | 4 in the patent, asphere |
| 6 | 0.852 | 1.049 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.04 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.594 | 0.325 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.591 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.367 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -48.119 | 1.0711E+00 | -2.8963E+00 | 9.3786E+00 | -2.192E+01 | 2.9827E+01 | -9.3618E+00 | -3.1826E+01 |
| 3 | 9.7071 | 1.5499E+00 | 1.8548E+01 | -6.4143E+02 | 1.1215E+04 | -1.1535E+05 | 7.2565E+05 | -2.7304E+06 |
| 4 | 28.298 | 2.3988E-01 | -1.0528E+01 | 2.9615E+02 | -5.0023E+03 | 5.2172E+04 | -3.4116E+05 | 1.3554E+06 |
| 5 | 27.864 | -2.0034E+00 | 6.3955E+00 | -1.5411E+01 | 3.0312E+00 | 1.3251E+02 | -4.8203E+02 | 8.3527E+02 |
| 6 | -7.2519 | -3.5664E-01 | 1.4907E+00 | -4.972E+00 | 1.1006E+01 | -1.694E+01 | 1.8976E+01 | -1.5167E+01 |
| 7 | -1.243 | 9.8594E-01 | -4.4503E+00 | 1.1621E+01 | -1.9838E+01 | 2.0879E+01 | -1.1394E+01 | 1.3257E+00 |
| 8 | -17.001 | -1.3612E-01 | -4.0459E+00 | 1.3375E+01 | -2.8815E+01 | 4.4466E+01 | -4.457E+01 | 2.6767E+01 |
| 9 | -2.9385 | -8.7056E-01 | 1.2393E+00 | -1.3197E+00 | 9.6162E-01 | -3.7044E-01 | 1.8284E-02 | 3.888E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.3983E+01 | -1.7956E+01 |
| 3 | 5.643E+06 | -4.9123E+06 |
| 4 | -2.9847E+06 | 2.7747E+06 |
| 5 | -7.4876E+02 | 2.8217E+02 |
| 6 | 7.5404E+00 | -1.6703E+00 |
| 7 | 1.3804E+00 | -4.3724E-01 |
| 8 | -8.6867E+00 | 1.1686E+00 |
| 9 | -1.3016E-02 | 1.3142E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.422 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.4 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.348 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.668 leads there.
