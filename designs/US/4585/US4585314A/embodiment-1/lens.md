# Reading lens for copiers with two magnifications, 33.0229 and 41.2932 mm

- lens: US4585314A/embodiment-1
- source: US4585314A
- example: First Embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 4.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that makes a small picture of a sheet of paper on the sensor of a digital copier or fax
machine, by Canon. The second group moves to change the magnification from 0.112 to 0.147, while
paper and sensor stay in place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 4 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | object distance | focal length | magnification | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 303.908 | 33.0229 | -0.112 | 10.51 | 38.5796 |
| 2 | 302.639 | 41.2932 | -0.1474 | 2.94 | 46.0585 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.093 | 2 | 1.76651 / 40.1 |  |
| 2 | 16.997 | 5.96 | air |  |
| 3 | 21.422 | 2.39 | 1.76168 / 27.5 |  |
| 4 | 31.905 | d4 | air |  |
| 5 | 24.705 | 3.26 | 1.69979 / 55.5 |  |
| 6 | -1900.55 | 0.5 | air |  |
| 7 | 22.59 | 3.49 | 1.69979 / 55.5 |  |
| 8 | -971.434 | 3.73 | air |  |
| 9 | -25.537 | 1.15 | 1.81265 / 25.4 |  |
| 10 | 18.664 | 2.24 | air |  |
| 11 | -391.15 | 1.97 | 1.76651 / 40.1 |  |
| 12 | -17.578 | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.0229 | mm | 0.132 | printed | head of the table |
| f_2 | focal length | position 2 | 41.2932 | mm | 0.165 | printed | head of the table |
| magnification_1 | magnification, with sign | position 1 | -0.112 |  | 0.000448 | printed | table |
| magnification_2 | magnification, with sign | position 2 | -0.1474 |  | 0.00059 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification of each
  position.
- Paper, first group and sensor stay in place, says the text. Calculated from the rounded
  magnifications, the distance from paper to sensor is 379.7 and 378.3 mm in the two positions.
- The focal lengths agree with the printed ones to six digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 4 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.69979 is the glass with 1.69680 at the
  d line.
