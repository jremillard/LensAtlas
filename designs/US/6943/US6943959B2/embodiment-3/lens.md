# Endoscope objective with two magnifications, embodiment 3

- lens: US6943959B2/embodiment-3
- source: US6943959B2
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.293
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Corporation from the patent "Objective optical system". It has 10
elements with spherical surfaces only. The focal length is 1 to 1.293 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d7 | d14 | d19 |
|---|---|---|---|---|---|
| 1 | 1 | 14 | 1.53 | 0.289 | 0.0372395 |
| 2 | 1.293 | 1.83 | 0.382 | 1.423 | 0.07104348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3053 | 1.883 / 40.76 | element 1 |
| 2 | 1.1448 | 0.5953 | air |  |
| 3 | infinity | 2.8619 | 1.8061 / 40.92 | element 2 |
| 4 | infinity | 0.4198 | air | stop |
| 5 | -2.0996 | 0.1908 | 1.69895 / 30.13 | element 3 |
| 6 | infinity | 0.7632 | 1.51633 / 64.14 | element 4 |
| 7 | -1.8687 | d7 | air |  |
| 8 | 3.6692 | 1.9079 | 1.755 / 52.32 | element 5 |
| 9 | -2.8708 | 0.6105 | air |  |
| 10 | -1.7515 | 0.3053 | 1.69895 / 30.13 | element 6 |
| 11 | -5.0808 | 0.1908 | air |  |
| 12 | 8.6695 | 0.9158 | 1.72916 / 54.68 | element 7 |
| 13 | -53.644 | 0.0763 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.4732 | 1.514 / 75 | element 8 |
| 16 | infinity | 1.5263 | air |  |
| 17 | infinity | 0.6105 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.6105 | 1.52 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.293 | mm | 0.00517 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1 at the wide position; the patent prints no scale.
  The object distances are those of the table (D0).
- Stop: the text says that the diaphragm stands behind the prism. The patent also prints its
  distance from surface 2 with the prism counted as air, D_A = 2.18. That is the rear face of the
  prism, surface 4 (calculated 2.180).
- The table was read by an AI from the text of the patent and traced before it was taken.
