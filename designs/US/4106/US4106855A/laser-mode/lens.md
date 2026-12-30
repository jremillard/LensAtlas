# Seeker mirror lens for a camera and a laser detector at once, 76 mm laser path at 1.06 um

- lens: US4106855A/laser-mode
- source: US4106855A
- example: TABLE 2, laser mode
- type: telescope objective
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 76.2
- wavelength_um: 1.06
- reading: AI

## Description

The laser path of a mirror lens that serves a camera and a laser detector at once. The light of a
laser at 1.06 um goes through the dome and two lenses to a mirror with its silver on the back. The
small second mirror is a lens that reflects visible light but lets the laser light through. The
light meets its second face almost at right angles, so a very narrow color filter can sit there. One
more lens focuses it through a glass plate onto the detector. By Martin Marietta, from the patent
"Lens element incorporating narrow bandpass filter and usable in dual mode".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say for which wavelength the refractive indices hold. They are used for all
  light here.
- The patent prints inches. All lengths are converted to mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 106.68. The patent prints it for the visible mode.
- Field: not given in the lens table.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 107.95 | 6.35 | 1.507 | dome L1, first face |
| 2 | sphere | 101.6 | 21.59 | air | dome L1, second face |
| 3 | sphere | 211.9884 | 17.78 | 1.602 | L2 |
| 4 | sphere | 355.4222 | 26.67 | air | L2 |
| 5 | sphere | -98.298 | 7.493 | 1.602 | corrector lens L3 |
| 6 | sphere | -98.298 | 16.8148 | air | corrector lens L3 |
| 7 | sphere | -125.5268 | 9.5758 | 1.569 | Mangin mirror M1, front |
| 8 | sphere | -170.18 | -9.5758 | mirror | Mangin mirror M1, silvered back |
| 9 | sphere | -125.5268 | -16.8148 | air | Mangin mirror M1, front, second pass |
| 10 | sphere | -98.298 | -7.493 | 1.602 | corrector lens L3, second pass |
| 11 | sphere | -98.298 | -16.8148 | air | corrector lens L3, second pass |
| 12 | sphere | -101.6 | -5.08 | 1.507 | lens L4, first face, lets the laser light through |
| 13 | sphere | -44.45 | -0.508 | air | lens L4, second face with the narrow color filter |
| 14 | sphere | -17.0942 | -9.906 | 1.774 | L5 |
| 15 | sphere | -14.2748 | -13.97 | air | L5 |
| 16 | sphere | infinity | -1.016 | 1.507 | glass plate of the detector |
| 17 | sphere | infinity | -3.302 | air | glass plate of the detector |
| 18 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | laser mode | 76.2 | mm | 0.305 | printed | TABLE 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
