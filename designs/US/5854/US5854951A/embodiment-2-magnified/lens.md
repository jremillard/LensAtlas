# Viewfinder, second embodiment, magnified mode, with the converter lens

- lens: US5854951A/embodiment-2-magnified
- source: US5854951A
- example: Second Embodiment, magnified mode, with the converter lens, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder with a real picture for a camera with several picture formats by Olympus. A weak lens
can be put in front of the eyepiece to enlarge the picture. The prism that turns the picture
upright is listed unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, the pupil of the eye, diameter 4.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.7059 | 4 | 1.6968 / 55.53 | element 1 |
| 2 | -19.3597 | 2 | air |  |
| 3 | 14.3443 | 21.3509 | 1.51633 / 64.15 | prism with two curved faces, unfolded, element 2 |
| 4 | -28 | 0.1 | air |  |
| 5 | infinity | 24.9498 | air |  |
| 6 | 199.7877 | 5.0502 | 1.51633 / 64.15 | element 3 |
| 7 | infinity | 1.0352 | air |  |
| 8 | 24.9504 | 2 | 1.51633 / 64.15 | element 4 |
| 9 | -47.5794 | 10 | air |  |
| 10 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.398700E-05 | -1.629500E-06 | 6.603500E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 6 to 9 |  | 29.9 | mm | 0.1 | printed | text of the second embodiment, 250 mm / 8.36 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 4 are those of the first embodiment, as the text says.
- The patent prints 7.81 and 32 mm for the eyepiece in the standard mode, 8.36 and 29 mm with the
  converter lens; the first number is the power as a magnifier, 250 mm divided by the focal
  length. The table gives 32.00 and 29.89 mm (250 / 29.89 = 8.36).
- The light leaves with -0.50 dioptres in both modes.
- The K of the aspheric surface is printed as 1 and read as the sphere, as the maker often counts;
  K = 1 in the usual sense changes the spot by less than the third digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
