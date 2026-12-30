# Eyepiece, 4 elements, 15.93 mm

- lens: US9715085B2/embodiment-7
- source: US9715085B2
- example: Embodiment 7, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by RICOH IMAGING COMPANY, LTD. from the patent "Eyepiece optical system". It has 4
elements and 5 aspheric surfaces. The focal length is 15.93 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 4.89.
- No image: the light leaves at -1, -4 and +2 diopters, as if from a point 1 m or 0.25 m in front of
  the eye, or toward a point 0.5 m behind it. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | object distance | d8 |
|---|---|---|---|---|---|
| 1 | 15.93 | not given | not given | 5.897 | 14.412 |
| 2 | 15.93 | not given | not given | 5.127 | 15.182 |
| 3 | 15.93 | not given | not given | 6.656 | 13.653 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.695 | 4.346 | 1.62133 / 24.9 | element 1, asphere |
| 2 | -11.405 | 0.1 | air |  |
| 3 | 9.716 | 6.244 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -14.24 | 1.827 | air | asphere |
| 5 | -9.366 | 1.7 | 1.62133 / 24.9 | element 3, asphere |
| 6 | 588.235 | 0.594 | air |  |
| 7 | 222.5 | 4.601 | 1.52538 / 56.3 | element 4 |
| 8 | -10.697 | d8 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.1817E-03 | 0.1502E-04 | -0.2586E-06 | 0.2820E-08 |
| 3 | 0 | -0.1450E-03 | -0.3489E-05 | 0.8000E-07 | -0.1007E-08 |
| 4 | 0 | 0.4161E-03 | -0.4326E-05 | 0.7561E-07 | -0.8003E-09 |
| 5 | 0 | 0.3082E-03 | -0.7022E-06 | 0.6635E-07 | -0.4050E-09 |
| 8 | 0 | 0.1323E-03 | 0.3607E-06 | 0.2447E-07 | -0.1391E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 7 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.05 | printed | lens table of Embodiment 7 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -4 | 1/m | 0.1 | printed | lens table of Embodiment 7 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 2 | 1/m | 0.1 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This example was missing after the reading by the program. An AI added it from the text.
- The object is the display of an electronic viewfinder. Its half diagonal is 4.89. The patent
  prints an exit angle of 17.1 degrees at -1 diopter for its corner. The three positions are the
  settings for the sight of the user.
