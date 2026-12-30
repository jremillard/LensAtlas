# Camera lens, 11 elements, 100 mm

- lens: US3972594A/embodiment
- source: US3972594A
- example: Embodiment, object at infinity in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus-type wide-angle photographic
lens system". It has 11 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.18 | 24.59 | 1.6779 / 55.33 | element 1 |
| 2 | 352.41 | 0.55 | air |  |
| 3 | 122.79 | 8.2 | 1.7859 / 44.24 | element 2 |
| 4 | 61.26 | 35.08 | air |  |
| 5 | 110.06 | 8.2 | 1.7859 / 44.24 | element 3 |
| 6 | 59.59 | 10.93 | air |  |
| 7 | 110.79 | 5.46 | 1.7859 / 44.24 | element 4 |
| 8 | 58.86 | 10.93 | air |  |
| 9 | 164.65 | 19.6 | 1.57501 / 41.49 | element 5 |
| 10 | -932.08 | 0.82 | air |  |
| 11 | 172.18 | 5.46 | 1.6968 / 55.62 | element 6 |
| 12 | 47.67 | 38.4 | 1.5927 / 35.54 | element 7 |
| 13 | -76.78 | 8.74 | air |  |
| 14 | -140.51 | 35.78 | 1.8044 / 39.62 | element 8 |
| 15 | -71.22 | 5.46 | 1.84666 / 23.88 | element 9 |
| 16 | 340.15 | 4.37 | air |  |
| 17 | -266.73 | 14.59 | 1.618 / 63.38 | element 10 |
| 18 | -76.4 | 0.82 | air |  |
| 19 | -547.36 | 15.57 | 1.618 / 63.38 | element 11 |
| 20 | -111.26 | 202.1334 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment, object at infinity in text.md |
| f_a | focal length of the front lens group | surfaces 1 to 4 | -253 | mm | 3 | printed | text.md, "f_Mov = 2.53f"; the front group is negative |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r4 is misprinted in its label (r_0.88) in the description; the claim has r_4 = 61.26 too.
- For an object at 1 m (magnification -0.095) the space d4 is 24.77 and the lens moves forward by
  11.59.
- The table was read by an AI from the text of the patent and traced before it was taken.
