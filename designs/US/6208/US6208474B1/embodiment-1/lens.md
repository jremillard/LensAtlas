# Scanner lens with a diffractive face, 4 elements, 55.8 mm, f/5

- lens: US6208474B1/embodiment-1
- source: US6208474B1
- example: Numerical value embodiment 1 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 55.8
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

- Object at a distance of 333.95 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.524 | 5.53 | 1.6968 / 55.5 | element 1 |
| 2 | 39.141 | 1.3 | air |  |
| 3 | 18.26 | 2.52 | 1.7225 / 29.2 | element 2, asphere |
| 4 | 10.574 | 6.2 | air | diffractive |
| 5 | infinity | 5.81 | air | stop |
| 6 | -9.725 | 2.6 | 1.71736 / 29.5 | element 3 |
| 7 | -13.856 | 1.32 | air |  |
| 8 | -56.737 | 4.07 | 1.62041 / 60.3 | element 4 |
| 9 | -17.561 | 45.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.11271E-05 | -1.70066E-07 | 1.82852E-09 | -8.67839E-12 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -0.000324049 | 2.05537E-06 | -4.26998E-07 | 1.14978E-08 | -9.93381E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.8 | mm | 0.223 | printed | numerical value embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C2 h^2 + C4 h^4 + ...) for the e line,
  546.1 nm.
- The object distance is calculated from the printed magnification -0.18898. The distance from the
  original to the image is then 409 mm.
- The table gives a focal length of 55.87 mm with the indices as printed. The printed one is a
  little shorter, as it should be for the green e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
