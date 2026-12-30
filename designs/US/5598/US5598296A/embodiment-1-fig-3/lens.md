# Telescope, 5 elements, angular magnification 7

- lens: US5598296A/embodiment-1-fig-3
- source: US5598296A
- example: Embodiment 1, FIG. 3, in text.md
- type: afocal telescope
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope half (one eye) by Olympus Optical Co., Ltd. from the patent "Prismatic telescope optical
system", shown in FIG. 3. It enlarges 7 times. The patent pairs telescopes of different
magnification that have nearly the same length and share one eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter 20.
- Half field: 3.49 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.084 | 4.2 | 1.50977 / 62.1 | element 1 |
| 2 | -37.5023 | 1.5 | 1.62606 / 39.21 | element 2 |
| 3 | -159.9508 | 15.7954 | air |  |
| 4 | infinity | 45.915 | 1.883 / 40.78 | plate |
| 5 | infinity | 1.9 | air |  |
| 6 | infinity | 45.915 | 1.883 / 40.78 | plate |
| 7 | infinity | 15.5 | air |  |
| 8 | 279.7727 | 1.2 | 1.7847 / 26.3 | element 3 |
| 9 | 11.1726 | 6 | 1.58313 / 59.38 | element 4 |
| 10 | -13.7884 | 0.25 | air |  |
| 11 | 13.6542 | 4 | 1.58913 / 61.18 | element 5 |
| 12 | -37.7519 | 11 | air |  |
| 13 | infinity | -1000.208 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fob | focal length of surfaces 1 to 3 |  | 79.45 | mm | 0.05 | printed | table of FIG. 3 (embodiment 1) in text.md |
| foc | focal length of surfaces 8 to 12 |  | 11.35 | mm | 0.01 | printed | table of FIG. 3 (embodiment 1) in text.md |
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 7 |  | 0.05 | printed | table of FIG. 3 (embodiment 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints are corrected with the same lens in embodiments 2 and 3: the radius of surface 3 is
  printed as 159.9508 and taken as -159.9508, and the first index is printed as 1.50997 and taken as
  1.50977. Then the focal length of the objective is 79.45 mm and the light leaves with exactly -1
  dioptre.
- The table gives light that leaves with -1.000 dioptres at the pupil of the eye, exactly as the
  patent says (a virtual image 1 m in front of the eye).
- The printed overall length, 142.1755 mm, is the sum of all spaces from surface 1 to surface 12.
- Field: the patent prints an apparent field of 48.82 degrees at the eye. Half of it divided by the
  magnification 7 gives 3.49 degrees in front of the telescope; it is calculated.
- The prism blocks are listed as plane blocks of glass, so the light path is unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
