# Objective for reading video disks, 3 elements, 1 mm

- lens: US4139266A/embodiment-3
- source: US4139266A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- magnification: -20
- numerical_aperture: 0.4
- wavelength_um: 0.6328
- reading: AI

## Description

An objective by Olympus for reading video disks with a helium-neon laser. 3 elements, all surfaces
spherical. It makes a picture 20 times as large as the disk. The disk lies in front of surface 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm. The Abbe number is at the d line.

## System

- Object at a distance of 0.2483 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.4.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.847 | 0.25 | 1.77859 / 25.7 | element 1 |
| 2 | -0.591 | 0.759 | air |  |
| 3 | 1.391 | 0.303 | 1.77859 / 25.7 | element 2 |
| 4 | 1.14 | 0.126 | air |  |
| 5 | 5.253 | 0.385 | 1.77859 / 25.7 | element 3 |
| 6 | -1.695 | -20.4015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Embodiment 3 in text.md |
| magnification | magnification |  | -20 |  | 0.1 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture of 0.4 is the one on the side of the disk.
- The table of the description prints 0.591 and 1.695 for the radii of surfaces 2 and 6. The claim
  has -0.591 and -1.695.
- The patent prints 3.03 for the thickness of element 2, in the description and in the claim. The
  decimal point is wrong: with 0.303 the printed focal lengths follow (whole lens 1.0, first element
  0.91, second and third 2.05).
- The patent prints a distance of 0.235 between the disk and surface 1, and a magnification of -20.
  The magnification changes fast with this distance. The value here, 0.2483, is calculated and gives
  exactly -20.
- The table was read by an AI from the text of the patent and traced before it was taken.
