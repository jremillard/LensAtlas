# Zoom lens for a compact camera, 9 elements, 82 to 158 mm, f/4.4 to 5.7

- lens: US5786944A/embodiment-20
- source: US5786944A
- example: Twentieth Embodiment, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.4 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A long zoom lens by Minolta for a camera without a mirror on 35 mm film. 9 elements, 3 aspheric
surfaces. The groups have positive, positive and negative power.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 82 | 4.4 | 5.21 | 12.899 | 28.0688 |
| 2 | 120 | 5.2 | 13.997 | 5.428 | 48.5303 |
| 3 | 158 | 5.7 | 18.31 | 1 | 69.3129 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.016 | 6 | 1.69350 / 50.29 | element 1 |
| 2 | -162.243 | 1 | air |  |
| 3 | -161.398 | 1.5 | 1.80518 / 25.43 | element 2 |
| 4 | 64.048 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | -111.894 | 0.956 | 1.51728 / 69.43 | element 3, asphere |
| 7 | 27.712 | 0.481 | air |  |
| 8 | 26.428 | 0.999 | 1.67339 / 29.25 | element 4 |
| 9 | 36.197 | 4.6 | air |  |
| 10 | 112.883 | 0.664 | 1.75000 / 25.14 | element 5 |
| 11 | 43.862 | 4.5 | 1.51728 / 69.43 | element 6 |
| 12 | -18.004 | 0 | air |  |
| 13 | infinity | d13 | air | flare cutter |
| 14 | -103.181 | 1 | 1.75450 / 51.57 | element 7 |
| 15 | 44.391 | 1.699 | air |  |
| 16 | 272.257 | 2.1 | 1.67339 / 29.25 | element 8, asphere |
| 17 | -19.223 | 0.52 | air |  |
| 18 | -15.051 | 0.9 | 1.78831 / 47.32 | element 9 |
| 19 | -99.766 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -5.1682E-05 | 2.1032E-07 | -9.5868E-09 | 1.468E-10 | -8.6682E-13 | -9.5748E-16 | 1.3103E-17 |
| 16 | 0 | -3.2114E-05 | 1.9507E-07 | 4.1842E-09 | -7.5382E-11 | 7.9392E-13 | -5.851E-16 | 2.0482E-18 |
| 19 | 0 | -4.9756E-05 | 6.425E-07 | -1.6276E-08 | 2.6982E-10 | -1.5553E-12 | 1.7043E-16 | -3.1331E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Twentieth Embodiment in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Twentieth Embodiment in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Twentieth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.16682E-12 for A12 of surface 6. It must be about -0.87E-12: only then is the
  picture sharp at full aperture (blur 0.05 instead of 5 mm at the long position), and the
  embodiment after it has -0.88700E-12. -0.86682E-12 is used, which differs from the print by the
  sign and one digit.
- The heading of the aspheric table names the nineteenth embodiment. The surface numbers fit this
  one.
- The patent does not print the distance of the image. The last thickness is calculated: 28.069,
  48.530, 69.313 mm at the 3 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
