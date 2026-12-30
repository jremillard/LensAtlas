# Scanner lens with a diffractive face, 4 elements, 77.16 mm, f/4

- lens: US6208474B1/embodiment-3
- source: US6208474B1
- example: Numerical value embodiment 3 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.16
- f_number: 4
- magnification: -0.15748
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Canon that reads documents in a scanner or copier, from the patent "Original reading lens
and original reading apparatus using the same". Four lenses stand nearly symmetrically around the
stop. A diffraction grating of fine rings on a flat glass plate near the stop corrects the color
errors, so that few lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), as far as the glass values show; so is the Abbe
  number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5461 um in the first
  order.

## System

- Object at a distance of 548.88 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.397 | 5.22 | 1.6968 / 55.5 | element 1 |
| 2 | 39.415 | 0.22 | air |  |
| 3 | 17.618 | 2.78 | 1.78472 / 25.7 | element 2 |
| 4 | 13.038 | 7.23 | air |  |
| 5 | infinity | 0.09 | air | stop |
| 6 | infinity | 2.6 | 1.51633 / 64.2 | diffractive, plate |
| 7 | infinity | 7.54 | air |  |
| 8 | -14.749 | 3.8 | 1.72825 / 28.5 | element 3 |
| 9 | -20.652 | 1.95 | air |  |
| 10 | -81.49 | 6.49 | 1.6968 / 55.5 | element 4 |
| 11 | -30.432 | 65.129 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 6 | -0.000332965 | -1.09619E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.16 | mm | 0.309 | printed | numerical value embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C2 h^2 + C4 h^4 + ...) for the e line,
  546.1 nm.
- The object distance is calculated from the printed magnification -0.15748. The distance from the
  original to the image is then 652 mm.
- The table gives a focal length of 77.45 mm with the indices as printed. The printed one is a
  little shorter, as it should be for the green e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
