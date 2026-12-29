# Camera lens, 4 elements, 33.91 mm, f/2.89

- lens: US5862000A/embodiment-1
- source: US5862000A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.91
- f_number: 2.89
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements and one aspheric surface. The focal length is 33.91 mm at f/2.89, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.245 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0391 | 2.7545 | 1.7432 / 49.31 | element 1 |
| 2 | 50.0294 | 0.92 | air |  |
| 3 | -36.9805 | 1 | 1.72825 / 28.46 | element 2 |
| 4 | 17.5343 | 2.49 | air |  |
| 5 | 40.7109 | 2.25 | 1.7859 / 44.19 | element 3 |
| 6 | -26.0206 | 10.2496 | air |  |
| 7 | -8.3616 | 1.4 | 1.52542 / 55.78 | element 4 |
| 8 | -11.8346 | 14.668315 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.1902E-05 | -7.6178E-07 | 1.0551E-08 | -7.6647E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.91 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.6687 | mm | 0.0587 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- Stop: the text puts the aperture stop between the second and the third lens element. As a second
  possibility it names the space between the third and the fourth.
