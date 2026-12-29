# Eyepiece, 5 elements, 25 mm

- lens: US6330115B1/claim-8
- source: US6330115B1
- example: Claim 8
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece by Leica Microsystems Wetzlar GmbH from the patent "Microscope eyepiece with 10.times.
magnification". It has 5 elements with spherical surfaces only. The focal length is 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the eye and is focused in the front focal plane of the eyepiece. The
  patent lists the surfaces from the other side, so the order is turned round here and all radii
  have the other sign. The remarks have the surface numbers of the patent's order, counted from 1.

## System

- Object at infinity.
- Stop: 21.3813 in front of surface 1, as printed in the patent.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 12.5.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.204 | 2.3 | 1.812653 / 25.19 | element 1, patent surface 9 |
| 2 | 36.763 | 7.4 | 1.776855 / 49.33 | element 2, patent surface 8 |
| 3 | -24.107 | 0.25 | air | patent surface 7 |
| 4 | 34.532 | 3.7 | 1.808207 / 46.16 | element 3, patent surface 6 |
| 5 | infinity | 2.7 | air | patent surface 5 |
| 6 | -30.176 | 6 | 1.812653 / 25.19 | element 4, patent surface 4 |
| 7 | -360.785 | 33.7931 | air | patent surface 3 |
| 8 | 31.101 | 7.3 | 1.812653 / 25.19 | element 5, patent surface 2 |
| 9 | 34.196 | -21.45996 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | printed magnification 10, which means 250 mm / 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Stop: it is the exit pupil of the eyepiece.
- Field: the patent prints a field number of 25.
