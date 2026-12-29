# Microscope objective, 8 elements, 45 mm, NA 0.16

- lens: US7158310B2/embodiment-1
- source: US7158310B2
- example: Embodiment 1
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.16
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 8 elements with spherical surfaces only. The focal length is 45 mm, the
numerical aperture on the side of the specimen 0.16. The printed magnification is 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 3.312.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9502 | 4.2171 | 1.497 / 81.54 | element 1, patent surface 13 |
| 2 | -15.5159 | 1.2469 | 1.48749 / 70.23 | element 2, patent surface 12 |
| 3 | 56.7065 | 0.35 | air | patent surface 11 |
| 4 | 11.3589 | 4.7695 | 1.497 / 81.54 | element 3, patent surface 10 |
| 5 | 269.1995 | 0.2307 | air | patent surface 9 |
| 6 | 7.5362 | 3.2971 | 1.43875 / 94.93 | element 4, patent surface 8 |
| 7 | -511.8307 | 1.8582 | 1.7725 / 49.6 | element 5, patent surface 7 |
| 8 | 4.8583 | 4.9712 | air | patent surface 6 |
| 9 | -7.6802 | 1.4037 | 1.741 / 52.64 | element 6, patent surface 5 |
| 10 | 11.4327 | 8.3841 | 1.497 / 81.54 | element 7, patent surface 4 |
| 11 | -11.9099 | 1.1909 | air | patent surface 3 |
| 12 | 18.0816 | 3.3114 | 1.51633 / 64.14 | element 8, patent surface 2 |
| 13 | -23.51 | 13.327 | air | patent surface 1 |
| 14 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0225 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 4: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 4.
