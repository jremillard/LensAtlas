# Telecentric inspection lens, 3x, working distance 125.09 mm

- lens: US12585096B2/embodiment-7
- source: US12585096B2
- example: Embodiment 7 in text.md
- type: telecentric lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.13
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

- Object at a distance of 125.09 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.130.
- Field: image heights up to 18.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.56 | 15.5 | 1.4586 / 90.2 | element 1 |
| 2 | -94.56 | 1.05 | air |  |
| 3 | 70.6 | 5.98 | 1.9861 / 16.48 | element 2 |
| 4 | 124.53 | 4.38 | air |  |
| 5 | 177 | 1.9 | 1.7521 / 25.05 | element 3 |
| 6 | 32.94 | 12.34 | 1.4586 / 90.2 | cemented, element 4 |
| 7 | -57.74 | 2.98 | air |  |
| 8 | -47.55 | 2.63 | 1.614 / 44.29 | element 5 |
| 9 | 36.73 | 13.91 | 1.883 / 40.81 | cemented, element 6 |
| 10 | -778 | 4.55 | air |  |
| 11 | infinity | 35 | 1.5168 / 64.17 | beam splitter prism, glass not printed |
| 12 | infinity | 7.22 | air |  |
| 13 | infinity | 5.6 | air | stop |
| 14 | -134.77 | 8.81 | 1.7234 / 37.96 | element 7 |
| 15 | -47.55 | 8.38 | air |  |
| 16 | -29.75 | 3.58 | 1.7015 / 41.24 | element 8 |
| 17 | 134.77 | 94.64 | air |  |
| 18 | 185.77 | 11.22 | 1.881 / 40.14 | element 9 |
| 19 | -778 | 102.893 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the printed distance, at 546 nm | -3 |  | 0.01 | printed | Embodiment 7 in text.md |
| image | distance from the last surface to the image | at 546 nm | 102.893 | mm | 0.3 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line, but its focal lengths belong to 546 nm (green, e
  line): with the indices for 546 nm, calculated from n and v, all nine single lenses follow to 0.01
  percent. The printed focal length of the whole lens, 143.161, does not follow (140.960), although
  the magnification and the image place do; it is left out below.
- The glass of the beam splitter prism is not printed. With BK7 (1.5168) the image falls on its
  printed place and the magnification is 3, so BK7 is used.
- Calculated at 546 nm: magnification -3.0009 (the text says 3 times), image 103.08 behind the last
  surface (printed 102.893).
- The numerical aperture 0.130 follows from the printed value NA f / WD = 0.149. Beams from object
  points up to 5 mm from the axis meet within 0.0027 mm (rms) in the image.
- The surface pairs R6/R7 and R10/R11 have no space between them; each is written as one cemented
  surface.
- Table 7 repeats the row of the beam splitter behind R6 by mistake. It is left out there.
- The field is the printed "full field of view image height" of 18.5 mm. The text does not say
  whether it is measured from the axis; it is taken so here, which is about 6.2 mm at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the printed indices are for the d line; LensAtlas said 546.1 nm under
  Conventions, against the note above. The table heads its columns with nd and vd, and only with the
  indices for 546 nm that follow from them do the printed focal lengths come out.
