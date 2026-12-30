# Eyepiece, 4 elements, 16.33 mm

- lens: US9715085B2/embodiment-6
- source: US9715085B2
- example: Embodiment 6, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by RICOH IMAGING COMPANY, LTD. from the patent "Eyepiece optical system". It has 4
elements and 5 aspheric surfaces. The focal length is 16.33 mm. The table gives 3 positions.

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
| 1 | 16.33 | not given | not given | 5.475 | 14.456 |
| 2 | 16.33 | not given | not given | 4.669 | 15.262 |
| 3 | 16.33 | not given | not given | 6.275 | 13.656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.831 | 5.703 | 1.63278 / 23.3 | element 1, asphere |
| 2 | -12.822 | 0.102 | air |  |
| 3 | 16.792 | 5.489 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -9.121 | 1.549 | air | asphere |
| 5 | -8.32 | 1.734 | 1.63278 / 23.3 | element 3, asphere |
| 6 | -368.548 | 1.124 | air |  |
| 7 | -45.886 | 4.62 | 1.52538 / 56.3 | element 4 |
| 8 | -9.979 | d8 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.799E-04 | -2.918E-06 | 2.131E-07 | -2.541E-09 |
| 3 | 0 | -6.763E-05 | -1.996E-06 | 1.147E-07 | -1.439E-09 |
| 4 | 0 | 4.375E-04 | 1.453E-06 | 7.849E-08 | -1.053E-09 |
| 5 | 0 | 5.088E-04 | 5.31E-06 | -1.182E-07 | 1.359E-09 |
| 8 | 0 | 1.2E-04 | 7.596E-07 | -8.277E-09 | 1.195E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.33 | mm | 0.0653 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 16.33 | mm | 0.0653 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 16.33 | mm | 0.0653 | printed | lens table of Embodiment 6 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.05 | printed | lens table of Embodiment 6 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -4 | 1/m | 0.1 | printed | lens table of Embodiment 6 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 2 | 1/m | 0.1 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object is the display of an electronic viewfinder. Its half diagonal is 4.89. The patent
  prints an exit angle of 16.7 degrees at -1 diopter for its corner. The three positions are the
  settings for the sight of the user.
