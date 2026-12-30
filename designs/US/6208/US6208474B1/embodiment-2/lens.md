# Scanner lens with a diffractive face, 4 elements, 54.9 mm, f/5

- lens: US6208474B1/embodiment-2
- source: US6208474B1
- example: Numerical value embodiment 2 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.9
- f_number: 5
- magnification: -0.18898
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Canon that reads documents in a scanner or copier, from the patent "Original reading lens
and original reading apparatus using the same". Four lenses stand nearly symmetrically around the
stop. A diffraction grating of fine rings on one lens face near the stop corrects the color errors,
so that few lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), as far as the glass values show; so is the Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5461 um in the first
  order.

## System

- Object at a distance of 331.73 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.206 | 3.42 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 26.939 | 0.29 | air |  |
| 3 | 18.218 | 3 | 1.7225 / 29.2 | element 2 |
| 4 | 11.796 | 4.09 | air | asphere |
| 5 | infinity | 4.42 | air | stop |
| 6 | -10.223 | 2.85 | 1.71736 / 29.5 | diffractive, element 3 |
| 7 | -15.425 | 0.3 | air |  |
| 8 | -48.098 | 3.18 | 1.62041 / 60.3 | element 4 |
| 9 | -15.404 | 55.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.28665E-03 | 1.26102E-05 | 9.8374E-08 | -2.43814E-10 | 8.78036E-12 |
| 4 | 0 | 1.60624E-03 | 7.10641E-05 | 9.9912E-07 | -4.40866E-09 | 2.94379E-10 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 6 | -0.000226804 | 1.20417E-06 | -3.02757E-08 | -3.06573E-09 | 5.0661E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.9 | mm | 0.22 | printed | numerical value embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C2 h^2 + C4 h^4 + ...) for the e line,
  546.1 nm.
- The object distance is calculated from the printed magnification -0.18898. The distance from the
  original to the image is then 409 mm.
- The table gives a focal length of 54.96 mm with the indices as printed. The printed one is a
  little shorter, as it should be for the green e line.
- The terms A of surfaces 1 and 4 belong to h^2; they change the curvature at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
