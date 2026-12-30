# Infrared lens with four plastic lenses, 4 elements, 2.11 mm, f/1.12

- lens: US11262560B2/embodiment-3
- source: US11262560B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.11
- f_number: 1.12
- half_field_deg: 38.4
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

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.237 | air |  |
| 2 | infinity | -0.237 | air | stop |
| 3 | 1.126 | 0.334 | 1.6164 | plastic, printed 1.642/22.41, asphere |
| 4 | 1.086 | 0.193 | air | asphere |
| 5 | 1.359 | 0.551 | 1.6164 | plastic, printed 1.642/22.41, asphere |
| 6 | 3.415 | 0.346 | air | asphere |
| 7 | -2.895 | 0.287 | 1.6164 | plastic, printed 1.642/22.41, asphere |
| 8 | -1.26 | 0.035 | air | asphere |
| 9 | 1.135 | 0.287 | 1.6164 | plastic, printed 1.642/22.41, asphere |
| 10 | 0.877 | 0.494 | air | asphere |
| 11 | infinity | 0.21 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.3 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.2116 | -5.1799E-02 | -1.0484E-01 | 4.0769E-01 | -5.9697E-01 | 2.9788E-01 | -1.4188E-01 | 7.5628E-02 |
| 4 | -0.84759 | -2.1665E-01 | -6.6371E-02 | 3.2704E-01 | -6.3087E-01 | 3.9685E-01 | -1.2803E-01 | 8.037E-02 |
| 5 | -0.19058 | -1.4131E-01 | 6.0706E-04 | 2.1486E-01 | -8.8372E-01 | 1.2274E+00 | -6.5417E-01 | 1.2615E-01 |
| 6 | -0.18903 | -4.5148E-02 | 3.1591E-01 | -1.2755E+00 | 1.923E+00 | -1.757E+00 | 9.3842E-01 | -1.9343E-01 |
| 7 | -153.47 | -1.961E-02 | 1.2094E+00 | -6.2331E+00 | 1.5125E+01 | -2.0617E+01 | 1.4775E+01 | -4.5115E+00 |
| 8 | -0.34918 | 6.2799E-01 | -1.5253E+00 | 2.7489E+00 | -2.7045E+00 | 1.3344E+00 | -3.6734E-01 | 1.8542E-01 |
| 9 | -2.3306 | -3.5894E-01 | -1.1429E-01 | 1.7494E-01 | 2.2891E-01 | -5.7268E-01 | 3.8333E-01 | -7.9528E-02 |
| 10 | -4.6583 | -7.3907E-02 | -3.8187E-01 | 7.4324E-01 | -7.8769E-01 | 4.5476E-01 | -1.3121E-01 | 1.2585E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | Table 5 in text.md |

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
