# Eyepiece, 4 elements, 15.93 mm

- lens: US9715085B2/embodiment-5
- source: US9715085B2
- example: Embodiment 5, in text.md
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
| 1 | 15.93 | not given | not given | 5.469 | 14.412 |
| 2 | 15.93 | not given | not given | 4.7 | 15.181 |
| 3 | 15.93 | not given | not given | 6.23 | 13.651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.185 | 5.427 | 1.63278 / 23.3 | element 1, asphere |
| 2 | -11.659 | 0.1 | air |  |
| 3 | 20.779 | 5.377 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -8.955 | 1.637 | air | asphere |
| 5 | -8.23 | 1.692 | 1.63278 / 23.3 | element 3, asphere |
| 6 | -168.167 | 1.04 | air |  |
| 7 | -42.542 | 4.477 | 1.52538 / 56.3 | element 4 |
| 8 | -9.754 | d8 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -0.5971E-03 | 0.1214E-04 | -0.3283E-06 | 0.5334E-08 |
| 3 | 0 | 0.1542E-03 | -0.8198E-05 | 0.2191E-06 | -0.2195E-08 |
| 4 | 0 | 0.4589E-03 | -0.7348E-06 | 0.1109E-06 | -0.1140E-08 |
| 5 | 0 | 0.4188E-03 | 0.6501E-05 | -0.1314E-06 | 0.1579E-08 |
| 8 | 0 | 0.1016E-03 | 0.1418E-05 | -0.1573E-07 | 0.1891E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 15.93 | mm | 0.0637 | printed | lens table of Embodiment 5 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.05 | printed | lens table of Embodiment 5 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -4 | 1/m | 0.1 | printed | lens table of Embodiment 5 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 2 | 1/m | 0.1 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This example was missing after the reading by the program. An AI added it from the text.
- The text of the patent lost the decimal points of three thicknesses (5427, 1637, 1692) and of
  5377. They are 5.427, 1.637, 1.692 and 5.377: so the focal length is the printed one.
- The object is the display of an electronic viewfinder. Its half diagonal is 4.89. The patent
  prints an exit angle of 17.1 degrees at -1 diopter for its corner. The three positions are the
  settings for the sight of the user.
