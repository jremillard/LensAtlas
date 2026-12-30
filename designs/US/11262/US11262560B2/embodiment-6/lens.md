# Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14

- lens: US11262560B2/embodiment-6
- source: US11262560B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 1.14
- half_field_deg: 38.15
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with four plastic lenses from the patent "Four-piece infrared single wavelength
lens system having specified relative focal lengths" by NEWMAX TECHNOLOGY CO., LTD.. It has 4 lens
elements. It works with one color of invisible light and is fast, as needed for cameras that measure
distance or recognize faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.05 | air | stop |
| 3 | 1.359 | 0.624 | 1.6228 | plastic, printed 1.643/22.47, asphere |
| 4 | 7.265 | 0.107 | air | asphere |
| 5 | -2.34 | 0.335 | 1.6228 | plastic, printed 1.643/22.47, asphere |
| 6 | -1.7 | 0.231 | air | asphere |
| 7 | -1.689 | 0.349 | 1.6228 | plastic, printed 1.643/22.47, asphere |
| 8 | -1.55 | 0.038 | air | asphere |
| 9 | 1.135 | 0.328 | 1.6228 | plastic, printed 1.643/22.47, asphere |
| 10 | 0.867 | 0.341 | air | asphere |
| 11 | infinity | 0.21 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.45 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.5539 | -7.3183E-02 | 7.4812E-01 | -2.9382E+00 | 5.9951E+00 | -7.0432E+00 | 3.6532E+00 | -5.5724E-01 |
| 4 | 44.217 | 3.759E-02 | -7.8659E-01 | 1.6492E+00 | -3.0834E+00 | 3.7445E+00 | -2.4191E+00 | 6.1981E-01 |
| 5 | 1.9654 | 2.3977E-01 | -1.2668E+00 | 4.9472E+00 | -9.1729E+00 | 1.0124E+01 | -6.1045E+00 | 1.5413E+00 |
| 6 | 0.72181 | 3.4334E-01 | -8.8049E-01 | 3.4713E+00 | -5.8989E+00 | 6.6746E+00 | -4.5191E+00 | 1.1861E+00 |
| 7 | 2.3708 | 5.6999E-01 | -6.8191E-01 | -1.2507E+00 | 8.5421E+00 | -1.6813E+01 | 1.6284E+01 | -6.3432E+00 |
| 8 | -1.2035 | -2.8058E-01 | 1.7406E+00 | -6.2547E+00 | 1.3265E+01 | -1.5684E+01 | 9.7672E+00 | -2.3563E+00 |
| 9 | -17.178 | -3.8482E-01 | 5.1407E-01 | -4.5068E+00 | 1.6125E+01 | -2.8312E+01 | 2.4529E+01 | -8.5204E+00 |
| 10 | -10.298 | 2.0857E-01 | -1.6207E+00 | 3.5327E+00 | -4.3409E+00 | 3.0474E+00 | -1.1422E+00 | 1.746E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | Table 11 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the patent prints the index and Abbe number at the d line, but its focal lengths hold for
  infrared light. With the d line indices the focal length would be 0.5 to 4 % off. The indices here
  are calculated from the printed focal lengths of the single lenses; within each patent they agree
  to about 0.002 for the same material. With them focal length and image distance fit.
- Wavelength: not printed. 0.85 um is an estimate from the calculated indices. The filter is taken
  as 1.510 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
