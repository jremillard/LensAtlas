# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US4029398A/embodiment-5
- source: US4029398A
- example: Embodiment 5 in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.6328
- reading: AI

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Objective for video
disks". It has 3 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are for 632.8 nm, the Abbe numbers for the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.029 | 0.305 | 1.49668 / 65 | element 1 |
| 2 | -1.004 | 0.149 | 1.77861 / 25.7 | element 2 |
| 3 | -2.07 | 0.606 | air |  |
| 4 | 0.878 | 0.758 | 1.77861 / 25.7 | element 3 |
| 5 | infinity | 0.3223856 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.009 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are listed in the direction of the light when a spot is written or read, from the
  laser to the disc. The patent numbers them from the disc: its surface 1 is the last one here. It
  calls the disc the object and gives the magnification as -35.
- In this direction the focus is sharp to about a hundredth of the focal length; in the other
  direction it is not sharp at all.
- The working distance is printed as 0.099. The paraxial focus is farther away in air, because the
  table leaves out the transparent cover layer of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
