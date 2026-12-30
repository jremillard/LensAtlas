# Telecentric inspection lens, 3x, working distance 125.8 mm

- lens: US12585096B2/embodiment-5
- source: US12585096B2
- example: Embodiment 5 in text.md
- type: telecentric lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.11
- wavelength_um: 0.5461
- reading: AI

## Description

Lens for a camera that measures parts in a machine. By Changzhou AAC Raytech Optronics Co., Ltd.,
from the patent "Camera telecentric lens". It is telecentric toward the object: a part keeps its
size in the picture when its distance changes a little. The picture is three times as large as the
part. A prism between the two halves lets light in to illuminate the part.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The printed results are for
  546 nm.

## System

- Object at a distance of 125.8 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.110.
- Field: image heights up to 18.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.579 | 25 | 1.4565 / 90.27 | element 1 |
| 2 | -303.748 | 13.155 | air |  |
| 3 | 92.722 | 4.91 | 2.0007 / 25.43 | element 2 |
| 4 | 137.913 | 22.14 | air |  |
| 5 | 89.098 | 1.9 | 1.6873 / 31.18 | element 3 |
| 6 | 29.588 | 11.678 | 1.4378 / 94.52 | cemented, element 4 |
| 7 | -48.658 | 2.275 | air |  |
| 8 | -48.08 | 2 | 1.6134 / 44.11 | element 5 |
| 9 | 31.824 | 24.999 | 1.801 / 34.97 | cemented, element 6 |
| 10 | -1779.217 | 4.55 | air |  |
| 11 | infinity | 40 | 1.5168 / 64.17 | beam splitter prism, glass not printed |
| 12 | infinity | 4.416 | air |  |
| 13 | infinity | 49.173 | air | stop |
| 14 | 60.825 | 25 | 1.6541 / 39.54 | element 7 |
| 15 | 129.079 | 13.756 | air |  |
| 16 | -38.759 | 2.987 | 1.5814 / 40.89 | element 8 |
| 17 | 84.578 | 67.379 | air |  |
| 18 | -264.872 | 15 | 1.8061 / 40.95 | element 9 |
| 19 | -85.506 | 88.675 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 546 nm | 167.106 | mm | 0.05 | printed | Embodiment 5 in text.md |
| m | magnification | object at the printed distance, at 546 nm | -3 |  | 0.01 | printed | Embodiment 5 in text.md |
| image | distance from the last surface to the image | at 546 nm | 88.675 | mm | 0.3 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line, but its focal lengths belong to 546 nm (green, e
  line): with the indices for 546 nm, calculated from n and v, all nine single lenses follow to 0.01
  percent and the whole lens to 0.00 percent.
- The glass of the beam splitter prism is not printed. With BK7 (1.5168) the image falls on its
  printed place and the magnification is 3, so BK7 is used.
- Calculated at 546 nm: magnification -2.9985 (the text says 3 times), image 88.65 behind the last
  surface (printed 88.675).
- The numerical aperture 0.110 follows from the printed value NA f / WD = 0.146. Beams from object
  points up to 5 mm from the axis meet within 0.0015 mm (rms) in the image.
- The surface pairs R6/R7 and R10/R11 have no space between them; each is written as one cemented
  surface.
- The field is the printed "full field of view image height" of 18.5 mm. The text does not say
  whether it is measured from the axis; it is taken so here, which is about 6.2 mm at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the printed indices are for the d line; LensAtlas said 546.1 nm under
  Conventions, against the note above. The table heads its columns with nd and vd, and only with the
  indices for 546 nm that follow from them do the printed focal lengths come out.
