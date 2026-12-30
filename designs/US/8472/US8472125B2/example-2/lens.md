# Zoom lens, 5 elements, 4.789 to 13.117 mm, f/4.84 to 6.95

- lens: US8472125B2/example-2
- source: US8472125B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.789 to 13.117
- f_number: 4.84 to 6.95
- half_field_deg: 39.11 to 19.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 8 aspheric surfaces. The focal length is 4.789 to
13.117 mm at f/4.84 to 6.95, with a half field of 39.11 to 19.55 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.21465 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.789 | 4.838 | 39.11 | 5.679 | 0.3 | 0.163 |
| 2 | 9.317 | 6.582 | 19.555 | 1.813 | 0.729 | 3.576 |
| 3 | 13.117 | 6.952 | 19.555 | 0.3 | 1.51 | 4.305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8677 | 0.8 | 1.80076 / 44.91 | element 1 |
| 2 | 3.4718 | d2 | air |  |
| 3 | 3.3928 | 1.1261 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 5.4212 | 1.3959 | air | asphere |
| 5 | 2.5214 | 1.7298 | 1.53048 / 55.72 | element 3, asphere |
| 6 | -7.2378 | d6 | air | asphere |
| 7 | 7 | 0.4293 | air |  |
| 8 | -13.2758 | 1.3837 | 1.7985 / 22.59 | element 4, asphere |
| 9 | 3.12 | 2.9872 | air | asphere |
| 10 | 7.467 | 1.9582 | 1.55389 / 42.65 | element 5, asphere |
| 11 | -16.9629 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.49491E-03 | -4.68477E-05 | -8.19213E-05 | -4.21206E-07 | 0 | 0 |
| 4 | 0 | -7.89969E-03 | 3.53362E-04 | -1.92721E-04 | 2.11383E-05 | 0 | 0 |
| 5 | 0 | -1.00241E-02 | -9.25022E-04 | -1.63782E-04 | -3.57058E-05 | 0 | 0 |
| 6 | 0 | 7.8003E-04 | -1.14129E-03 | -1.10596E-04 | 2.09199E-05 | 0 | 0 |
| 8 | 0 | -1.80962E-02 | -1.77796E-03 | 4.63273E-03 | -1.72488E-03 | 0 | 0 |
| 9 | 0 | -1.53208E-02 | 4.37149E-03 | -9.49467E-05 | -8.66214E-05 | 0 | 0 |
| 10 | 0 | -2.06397E-03 | -3.83473E-04 | 6.96913E-05 | -1.60985E-06 | -1.4275E-07 | -3.70481E-09 |
| 11 | 0 | -2.36291E-03 | 1.1406E-05 | -6.17666E-05 | 1.10643E-05 | -4.70765E-07 | -5.73691E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.789 | mm | 0.0192 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.861 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.11 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.317 | mm | 0.0373 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 13.117 | mm | 0.0525 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
