# Telecentric inspection lens, 3x, working distance 42.231 mm

- lens: US12585096B2/embodiment-6
- source: US12585096B2
- example: Embodiment 6 in text.md
- type: telecentric lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.1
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

- Object at a distance of 42.231 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.100.
- Field: image heights up to 18.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.384 | 19.944 | 1.5525 / 63.37 | element 1 |
| 2 | -48.27 | 9.754 | air |  |
| 3 | 36.885 | 20 | 2.1042 / 17.02 | element 2 |
| 4 | 22.192 | 29.194 | air |  |
| 5 | 30.259 | 5.325 | 2.1042 / 17.02 | element 3 |
| 6 | 30.252 | 7.248 | 1.5922 / 68.28 | cemented, element 4 |
| 7 | -37.219 | 1.494 | air |  |
| 8 | -34.234 | 2 | 1.8554 / 36.6 | element 5 |
| 9 | 21.803 | 7.276 | 1.5891 / 61.15 | cemented, element 6 |
| 10 | -43.557 | 5.716 | air |  |
| 11 | infinity | 38.055 | 1.8467 / 23.78 | beam splitter prism, glass not printed |
| 12 | infinity | 6.297 | air |  |
| 13 | infinity | 16.548 | air | stop |
| 14 | -7770.872 | 3.015 | 1.7847 / 25.72 | element 7 |
| 15 | -55.105 | 22.061 | air |  |
| 16 | -23.228 | 7.823 | 1.6727 / 32.18 | element 8 |
| 17 | -70.012 | 2.66 | air |  |
| 18 | -26.907 | 15 | 1.6595 / 57.35 | element 9 |
| 19 | -28.642 | 200.645 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 546 nm | 92.494 | mm | 0.05 | printed | Embodiment 6 in text.md |
| m | magnification | object at the printed distance, at 546 nm | -3 |  | 0.01 | printed | Embodiment 6 in text.md |
| image | distance from the last surface to the image | at 546 nm | 200.645 | mm | 0.3 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line, but its focal lengths belong to 546 nm (green, e
  line): with the indices for 546 nm, calculated from n and v, all nine single lenses follow to 0.01
  percent and the whole lens to 0.00 percent.
- The glass of the beam splitter prism is not printed. BK7 does not fit here. With 1.8467 / 23.78, a
  usual glass, the printed focal length follows to 0.01 percent and the magnification is 2.997, so
  this glass is used.
- Calculated at 546 nm: magnification -2.9966 (the text says 3 times), image 200.51 behind the last
  surface (printed 200.645).
- The numerical aperture 0.100 follows from the printed value NA f / WD = 0.219. Beams from object
  points up to 5 mm from the axis meet within 0.0034 mm (rms) in the image.
- The surface pairs R6/R7 and R10/R11 have no space between them; each is written as one cemented
  surface.
- The field is the printed "full field of view image height" of 18.5 mm. The text does not say
  whether it is measured from the axis; it is taken so here, which is about 6.2 mm at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the printed indices are for the d line; LensAtlas said 546.1 nm under
  Conventions, against the note above. The table heads its columns with nd and vd, and only with the
  indices for 546 nm that follow from them do the printed focal lengths come out.
