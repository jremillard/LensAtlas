# Off-axis three-mirror infrared system with an aspheric folding mirror, 13.5 x 27 degrees, F/1.7 by F/0.8

- lens: US5331470A/table-1
- source: US5331470A
- example: Table 1, in text.md
- type: infrared telescope
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

An all-mirror camera for heat radiation, meant to help drivers see at night. Three curved mirrors
and a folding mirror stand so that none blocks the light. The folding mirror sits at the stop and
has a slightly wavy surface that removes the unsharpness of the very wide opening.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The refractive index of the window is as printed. Mirrors have no color error.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: 0.745.
- Half field: 60.75 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 3.533 | -2.166 | mirror | primary mirror |
| 2 | even asphere | 6.643 | 2.166 | mirror | secondary mirror |
| 3 | even asphere | infinity | -2.093 | mirror | folding mirror with an aspheric surface, stop |
| 4 | even asphere | 5.155 | 2.193 | mirror | third mirror |
| 5 | sphere | infinity | 0.1 | 2.6 | zinc sulfide window |
| 6 | sphere | infinity | 0.05 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.4161 | 3.607E-03 | 1.421E-04 |
| 2 | -0.83643 | 1.027E-04 | -3.942E-05 |
| 3 | 0 | 7.457E-04 | 3.12E-05 |
| 4 | 0.4943 | -7.711E-05 | 9.569E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification of the first two mirrors | focal length of the third mirror divided by that of the whole | 2 |  | 0.13 | printed | text, "an afocal magnification of 2x" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say which unit the lengths have; it is probably the inch. They are kept as mm
  here.
- Off-axis system: all surfaces are centered on one axis, but only light from 47.25 to 60.75 degrees
  above the axis is used, 27 degrees wide. The mirrors are cut to these parts, so nothing stands in
  the way. A ray trace must aim at the stop, because the light meets the first mirror far from the
  axis.
- The stop is not round: 1.49 high and 2.98 wide. The head and the aperture line use the height; the
  entrance pupil is half as large as the stop.
- The focal length is not printed; 1.2567 is calculated.
- Close to the axis, which is not used, the image lies about 0.02 to 0.04 before the printed plane;
  at the used angles it lies in it.
- The formula of the surfaces is missing in the text. d, e and f are taken as the powers 4, 6 and 8,
  and CC as K; with other signs the picture is not sharp.
- Rays that fill the stop, from the middle and the corners of the field, meet within 0.0012 (rms
  diameter).
- The table was read by an AI from the text of the patent and traced before it was taken.
