# Telecentric inspection lens, 3x, working distance 104.376 mm

- lens: US12585096B2/embodiment-3
- source: US12585096B2
- example: Embodiment 3 in text.md
- type: telecentric lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.082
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

- Object at a distance of 104.376 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.082.
- Field: image heights up to 18.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.848 | 12.516 | 1.5111 / 60.48 | element 1 |
| 2 | -377.189 | 2.864 | air |  |
| 3 | 41.519 | 3.721 | 2.1042 / 17.02 | element 2 |
| 4 | 89.197 | 5.575 | air |  |
| 5 | 64.7 | 2.542 | 2.1042 / 17.02 | element 3 |
| 6 | 34.974 | 8.513 | 1.4378 / 94.52 | cemented, element 4 |
| 7 | -49.233 | 2.454 | air |  |
| 8 | -44.467 | 7 | 1.6889 / 31.19 | element 5 |
| 9 | 18.977 | 16 | 1.5796 / 53.71 | cemented, element 6 |
| 10 | -125.141 | 3.802 | air |  |
| 11 | infinity | 35 | 1.7552 / 27.5 | beam splitter prism, glass not printed |
| 12 | infinity | 3.609 | air |  |
| 13 | infinity | 5.303 | air | stop |
| 14 | 15.687 | 8.116 | 1.575 / 41.51 | element 7 |
| 15 | -34.044 | 1.835 | air |  |
| 16 | -23.472 | 8.008 | 1.883 / 40.85 | element 8 |
| 17 | 17.293 | 110.805 | air |  |
| 18 | 56.766 | 20 | 1.8467 / 23.78 | element 9 |
| 19 | 95.093 | 24.954 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 546 nm | 192.943 | mm | 0.05 | printed | Embodiment 3 in text.md |
| m | magnification | object at the printed distance, at 546 nm | -3 |  | 0.01 | printed | Embodiment 3 in text.md |
| image | distance from the last surface to the image | at 546 nm | 24.954 | mm | 0.3 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line, but its focal lengths belong to 546 nm (green, e
  line): with the indices for 546 nm, calculated from n and v, all nine single lenses follow to 0.01
  percent and the whole lens to 0.00 percent.
- The glass of the beam splitter prism is not printed. BK7 does not fit here. With 1.7552 / 27.5, a
  usual glass, the printed focal length follows to 0.01 percent and the magnification is 3.000, so
  this glass is used.
- Calculated at 546 nm: magnification -2.9999 (the text says 3 times), image 24.69 behind the last
  surface (printed 24.954).
- The numerical aperture 0.082 follows from the printed value NA f / WD = 0.152. Beams from object
  points up to 5 mm from the axis meet within 0.0026 mm (rms) in the image.
- The surface pairs R6/R7 and R10/R11 have no space between them; each is written as one cemented
  surface.
- The field is the printed "full field of view image height" of 18.5 mm. The text does not say
  whether it is measured from the axis; it is taken so here, which is about 6.2 mm at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the printed indices are for the d line; LensAtlas said 546.1 nm under
  Conventions, against the note above. The table heads its columns with nd and vd, and only with the
  indices for 546 nm that follow from them do the printed focal lengths come out.
