# Eyepiece of a single-lens reflex camera with its prism, 2 elements, 70.3 mm

- lens: US4593984A/embodiment-1
- source: US4593984A
- example: Embodiment 1, table 1 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Minolta, from the patent "Viewfinder lens system".
The eye looks through a negative and a positive lens and the long roof prism at the picture on the
focusing screen. One face is aspheric, so small errors in mounting the lenses do little harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: the picture on the focusing screen, which touches surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 77.6909 | 1.5168 / 64.12 | roof prism, unfolded |
| 2 | infinity | 3.3 | air |  |
| 3 | -138.227 | 1 | 1.71736 / 29.42 | element 1 |
| 4 | 67.502 | 3.4 | air |  |
| 5 | 28.996 | 3.8 | 1.58913 / 61.11 | element 2, asphere |
| 6 | -71.445 | 17 | air |  |
| 7 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -1.6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the surfaces 3 to 6 |  | 70.279 | mm | 0.281 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric constant epsilon is 1 for a sphere. The conic constant here is one less; with it the
  light is sharpest.
- The table begins at the prism, with a distance of 0.0 from the focusing screen. The light then
  leaves with -1.51 dioptres at the eye. The patent prints -1.00 dioptres for some of its
  embodiments. That needs a screen about 2.5 mm farther away; probably the screen or a field lens
  was left out of the table.
- Surface 7 is the place of the eye.
- For adjusting the sharpness only the second element moves: spaces 2 and 4 of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
