# Viewfinder with two magnifications, first embodiment, 0.50 and 0.56

- lens: US5854951A/embodiment-1
- source: US5854951A
- example: First Embodiment, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder with a real picture for a camera with several picture formats by Olympus. The
eyepiece lens moves between two places, so that the frames of all formats look nearly equally
large. The prism that turns the picture upright is listed unfolded.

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

| position | angular magnification | d5 | d7 |
|---|---|---|---|
| 1 | 0.505 | 30.507 | 1 |
| 2 | 0.559 | 28.9339 | 2.5727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.7059 | 4 | 1.6968 / 55.53 | element 1 |
| 2 | -19.3597 | 2 | air |  |
| 3 | 14.3443 | 21.3509 | 1.51633 / 64.15 | prism with two curved faces, unfolded, element 2 |
| 4 | -28 | 0.1 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 21.0074 | 3 | 1.6968 / 55.53 | element 3 |
| 7 | -20.4099 | d7 | air |  |
| 8 | -14.2906 | 1 | 1.65844 / 50.86 | element 4 |
| 9 | -67.572 | 8 | air |  |
| 10 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.398700E-05 | -1.629500E-06 | 6.603500E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.505 |  | 0.004 | printed | text, data of the example |
| f_eyepiece_1 | focal length of the eyepiece, surfaces 6 to 9 | position 1 | 30 | mm | 0.1 | printed | text of the first embodiment |
| f_eyepiece_2 | focal length of the eyepiece, surfaces 6 to 9 | position 2 | 27 | mm | 0.1 | printed | text of the first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are the standard mode and the magnified mode. The table prints their names
  exchanged: d5 = 30.507 and d7 = 1.00 give the eyepiece of 30 mm and the magnification 0.505,
  which the text calls the standard mode; d5 = 28.9339 and d7 = 2.5727 give 27 mm.
- The patent prints the magnification 0.505 for the standard mode and 0.51 for the magnified mode.
  The first follows from the table. The second does not fit the focal lengths of the eyepiece, 30
  and 27 mm, printed in the same sentence and confirmed by the table; from these it is 0.56, as
  the table gives it.
- The light leaves with -0.50 dioptres in both modes, and the picture of the objective lies
  exactly on the field frame, surface 5.
- The K of the aspheric surface is printed as 1 and read as the sphere, as the maker often counts;
  K = 1 in the usual sense changes the spot by less than the third digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
