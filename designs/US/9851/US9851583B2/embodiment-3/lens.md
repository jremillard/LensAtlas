# Camera lens, 6 elements, 44 mm, f/2.86

- lens: US9851583B2/embodiment-3
- source: US9851583B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 44
- f_number: 2.86
- half_field_deg: 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung from the patent "Single focus lens and photographic apparatus including the
same". It has 6 elements with 5 aspheric surfaces. The focal length is 44 mm at f/2.86, with a half
field of 26.65 degrees. One lens behind the stop moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 44 | 2.86 | 26.65 | infinity | 1.5 | 5.3787 |
| 2 | not given | not given | not given | 425.3 | 2.9493 | 3.9294 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.71513 | 1.1 | 1.74154 / 27.5550 |  |
| 2 | -51.34736 | 0.8 | air |  |
| 3 | 18.02034 | 3.917639 | 1.764534 / 50.1012 | asphere |
| 4 | -42.20775 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | 43.30592 | 1.1 | 1.682643 / 31.7616 |  |
| 7 | 13.73679 | d7 | air | asphere |
| 8 | -91.92472 | 3.795495 | 1.732872 / 52.2029 |  |
| 9 | -11.54214 | 1.1 | 1.54608 / 45.3692 |  |
| 10 | -62.71292 | 6.108159 | air |  |
| 11 | -43.748 | 2.2 | 1.575843 / 68.8668 | asphere |
| 12 | -1000 | 18 | air | asphere |
| 13 | infinity | 3 | 1.516798 / 64.1983 | plane plate |
| 14 | infinity | 0.949614 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.304371 | -1.99965E-05 | -4.52645E-08 | -6.74608E-10 | -4.78172E-12 |
| 4 | 2.034216 | 1.82519E-05 | -4.57578E-08 | -3.9901E-10 | -2.60391E-12 |
| 7 | 0.650602 | -1.20154E-05 | -2.47212E-07 | 1.90292E-09 | -9.69801E-11 |
| 11 | -13.463725 | -1.98852E-04 | 3.45893E-07 | -6.68328E-09 | 1.95671E-11 |
| 12 | 20 | -1.51948E-04 | 3.62706E-07 | -3.1388E-09 | 7.11286E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44 | mm | 0.176 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance of position 2: the patent says 400 mm "for example". At the distance given here,
  calculated, the image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
