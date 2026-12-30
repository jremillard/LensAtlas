# Infrared mirror telescope for thermal cameras, 15x, five germanium lenses

- lens: US4600265A/example-5
- source: US4600265A
- example: Example 5, in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. A large hollow mirror and a
smaller lens with a mirror on its back catch the light, and small germanium lenses make it parallel
again. The beam that leaves is 15 times narrower. The front lenses of the eyepiece form an air lens
that corrects the picture edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All lenses are of germanium. The patent prints no index; 4.00322 at 10 um gives every printed
  focal length of the single lenses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 262.5.
- Half field: 1.62 degrees.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -845.25 | -308.1 | mirror | primary mirror, R13 |
| 2 | sphere | infinity | -12.7 | 4.00322 | secondary, germanium, R11 |
| 3 | sphere | -1488.4 | 12.7 | mirror | mirror side of the secondary, R12 |
| 4 | sphere | infinity | 267.8 | air | secondary, germanium, R11 |
| 5 | sphere | -508 | 6.35 | 4.00322 | germanium, R10 |
| 6 | sphere | -190.96 | 50.47 | air | R9 |
| 7 | sphere | -100.24 | 6.6 | 4.00322 | germanium, R8 |
| 8 | sphere | -309.18 | 5.21 | air | R7 |
| 9 | sphere | -72.83 | 6.14 | 4.00322 | germanium, R6 |
| 10 | sphere | -60.15 | 0.51 | air | R5 |
| 11 | sphere | -155.33 | 4.65 | 4.00322 | germanium, R4 |
| 12 | sphere | -104.66 | 0.5 | air | R3 |
| 13 | sphere | 92.83 | 4.2 | 4.00322 | germanium, R2 |
| 14 | sphere | 105.94 | 40 | air | R1 |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 15 |  | 0.1 | printed | text, "a magnification of X15" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.08 dioptres, and
  the calculated magnification is 15.00.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The lenses stand behind the primary mirror, which has a hole; the middle of the beam is blocked.
- The entrance pupil is 15 times the printed exit pupil of 17.5 mm. The half field is calculated
  from the printed 46 degrees at the exit pupil. The last thickness, 40, is a choice; the distance
  of the exit pupil is not printed.
- Two corrected misprints, each with its own proof. The radius R12 is printed as 1578.4, but the
  printed focal length of this element, -186.0, needs 1489; 1488.4 is taken. The distance to the
  primary mirror is printed as -320.8; all other examples have -308.1. As printed the telescope is
  not afocal (17 dioptres) and magnifies 12.8 times; with both corrections it magnifies 15.00 times
  and the light leaves with -0.08 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
