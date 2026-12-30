# Optical disc lens, 5 elements, 8.9494 mm

- lens: US4256374A/embodiment-2
- source: US4256374A
- example: EMBODIMENT 2 in text.md
- type: optical disc lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9494
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by MCA Discovision for writing and reading video discs, for parallel light and a disc
surface without a cover. It has five elements in four groups. The indices are for the wavelength
that reads the disc, which the text does not name.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those for the reading wavelength, which the text does not name.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4865 | 3.478 | 1.526 / 64.17 | element 1 |
| 2 | -14.7279 | 1.8043 | air |  |
| 3 | -11.2958 | 1.5 | 1.7887 / 27.58 | element 2 |
| 4 | -44.0165 | 5.2846 | air |  |
| 5 | 10.926 | 3.8669 | 1.5117 / 56.41 | element 3 |
| 6 | -12.0589 | 2 | 1.8442 / 25.43 | element 4 |
| 7 | -21.6825 | 3.2154 | air |  |
| 8 | 4.6723 | 3.9509 | 1.7637 / 44.77 | element 5 |
| 9 | 6.5338 | 1.664397 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9494 | mm | 0.0358 | printed | EMBODIMENT 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the disc to the light source. Here they run the other way, with
  the light.
- The two printed focal lengths are exchanged: 8.9494 (printed for embodiment 1) follows to 5 digits
  from the indices of embodiment 2, and 9.1383 (printed for embodiment 2) from those of embodiment
  1.
- The table prints the cemented surface 4 twice. The patent prints the RMS wavefront error of the
  lens and a working distance of 1.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
