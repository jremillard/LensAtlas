# Wide-angle lens, 4 elements, 1.401 mm, f/2.2

- lens: US11644645B2/embodiment-1
- source: US11644645B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.401
- f_number: 2.2
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
4 elements and 8 aspheric surfaces. The focal length is 1.401 mm at f/2.2, with a half field of 57.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.489 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.793 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.793 | air | printed place of the stop |
| 2 | -7.178 | 0.304 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 2.432 | 0.498 | air | 2 in the patent, asphere |
| 4 | 3.243 | 0.898 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | 3.803 | 0.069 | air | 4 in the patent, asphere |
| 6 | 0.902 | 0.899 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -0.776 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.035 | 0.336 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.6 | 0.318 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.459 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -74.673 | 8.1623E-01 | -1.1771E+00 | -1.9339E-01 | 1.1783E+01 | -4.3232E+01 | 8.2895E+01 | -9.1095E+01 |
| 3 | 11.378 | 1.3775E+00 | -3.9706E+00 | 2.2027E+01 | 1.3342E+01 | -1.3039E+03 | 1.001E+04 | -3.5793E+04 |
| 4 | 45.576 | -1.2847E-01 | -6.084E+00 | 1.2704E+02 | -1.5653E+03 | 7.2957E+03 | 3.0554E+04 | -5.2962E+05 |
| 5 | -99.89 | -1.7148E+00 | 4.3628E+00 | -7.6608E+00 | -3.919E+01 | 3.2232E+02 | -1.0645E+03 | 1.9237E+03 |
| 6 | -6.4493 | -5.2258E-01 | 2.9377E+00 | -1.6561E+01 | 5.8898E+01 | -1.3491E+02 | 1.6253E+02 | -3.6228E+01 |
| 7 | -1.4764 | 1.5239E+00 | -6.8957E+00 | 2.3827E+01 | -6.5769E+01 | 1.3008E+02 | -1.755E+02 | 1.5237E+02 |
| 8 | -2.4078 | -3.6905E-01 | -1.9276E+00 | 4.9025E+00 | -8.981E+00 | 1.484E+01 | -1.7728E+01 | 1.3358E+01 |
| 9 | -4.6973 | -2.8394E-01 | -4.2564E-01 | 1.672E+00 | -2.589E+00 | 2.4468E+00 | -1.4869E+00 | 5.6459E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.4167E+01 | -1.3507E+01 |
| 3 | 6.3759E+04 | -4.5518E+04 |
| 4 | 2.3352E+06 | -3.5568E+06 |
| 5 | -1.8591E+03 | 7.5282E+02 |
| 6 | -1.2614E+02 | 9.6534E+01 |
| 7 | -7.6496E+01 | 1.6843E+01 |
| 8 | -5.6437E+00 | 1.0173E+00 |
| 9 | -1.2165E-01 | 1.1333E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.401 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.4 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.489 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.793 leads there.
