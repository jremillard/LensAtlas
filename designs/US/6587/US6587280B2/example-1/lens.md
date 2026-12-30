# Zoom lens for a video camera, 11 elements, 1 to 9.66 mm, f/1.65 to 3.25

- lens: US6587280B2/example-1
- source: US6587280B2
- example: EXAMPLE 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.66
- f_number: 1.65 to 3.25
- half_field_deg: 28.75 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a video camera with a range of nearly ten to one. 11 elements, 4 aspheric
surfaces. The plate at the end stands for the filters in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.12 | 0.79 | 0.96 | 0.84 | 0.34 | 0.6744 |
| 2 | 5.62 | not given | not given | 2.43 | 0.16 | 0.35 | 0.59 | 0.6 | 0.6818 |
| 3 | 9.66 | 3.25 | 3.25 | 2.82 | 0.1 | 0.17 | 0.99 | 0.2 | 0.6739 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.656 | 0.17 | 1.846660 / 23.8 | element 1 |
| 2 | 3.415 | 0.83 | 1.772499 / 49.6 | element 2 |
| 3 | -28.421 | 0.04 | air |  |
| 4 | 3.038 | 0.44 | 1.804000 / 46.6 | element 3 |
| 5 | 6.343 | d5 | air |  |
| 6 | 2.172 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.736 | 0.31 | air |  |
| 8 | -1.116 | 0.12 | 1.882997 / 40.8 | element 5 |
| 9 | 2.54 | 0.02 | air |  |
| 10 | 1.764 | 0.35 | 1.846660 / 23.8 | element 6, asphere |
| 11 | -1.655 | 0.12 | 1.834807 / 42.7 | element 7 |
| 12 | -8.048 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.558 | 0.65 | 1.583130 / 59.4 | element 8, asphere |
| 15 | -35.214 | d15 | air | asphere |
| 16 | 1.809 | 0.12 | 1.922860 / 18.9 | element 9 |
| 17 | 1.073 | 0.77 | 1.677900 / 55.3 | element 10 |
| 18 | -2.93 | d18 | air | asphere |
| 19 | -11.272 | 0.12 | 1.834807 / 42.7 | element 11 |
| 20 | 3.507 | 0.18 | air |  |
| 21 | infinity | 0.9 | 1.516330 / 64.2 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -2.53361 | 8.27549E-04 | -4.3555E-02 | 1.25833E+00 | -6.76378E+00 | 4.04097E+00 |
| 14 | -0.50682 | -2.48837E-02 | 2.11642E-02 | -8.84008E-03 | 0 | 0 |
| 15 | -2313.11 | 2.5176E-03 | 3.37468E-02 | -2.18694E-02 | 3.00891E-03 | 0 |
| 18 | -33.3565 | -7.38446E-02 | 2.2309E-01 | -2.34178E-01 | 9.8442E-02 | 1.72948E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.014 | printed | lens table of EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 5.62 | mm | 0.0787 | printed | lens table of EXAMPLE 1 in text.md |
| f_3 | focal length | position 3 | 9.66 | mm | 0.1352 | printed | lens table of EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints E = -3.00891E-03 for A10 of surface 15. The minus sign is wrong (example 2 has
  +3.09788E-03): with +3.00891E-03 the light is sharp at full aperture, on the axis and at the edge
  of the field.
- The patent gives all lengths for a focal length of 1 at the wide-angle end, with two or three
  decimals. So the calculated focal lengths differ from the printed ones by up to 1.3 percent.
- The patent does not print the distance of the image. The last thickness is calculated: 0.674,
  0.682, 0.674 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
