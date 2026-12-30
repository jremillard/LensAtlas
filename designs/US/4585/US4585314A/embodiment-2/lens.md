# Reading lens for copiers with two magnifications, 28.6195 and 36.5594 mm

- lens: US4585314A/embodiment-2
- source: US4585314A
- example: Second Embodiment, in text.md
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
| 1 | 263.562 | 28.6195 | -0.112 | 8.66 | 33.0911 |
| 2 | 269.561 | 36.5594 | -0.1471 | 1.45 | 40.1147 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.339 | 1.74 | 1.76651 / 40.1 |  |
| 2 | 15.329 | 5.85 | air |  |
| 3 | 19.517 | 2.08 | 1.76168 / 27.5 |  |
| 4 | 28.74 | d4 | air |  |
| 5 | 21.938 | 3.16 | 1.69979 / 55.5 |  |
| 6 | -105.87 | 0.47 | air |  |
| 7 | 17.205 | 2.64 | 1.69979 / 55.5 |  |
| 8 | 50.988 | 3.24 | air |  |
| 9 | -31.108 | 1 | 1.81265 / 25.4 |  |
| 10 | 14.83 | 1.75 | air |  |
| 11 | 404.91 | 2.16 | 1.76651 / 40.1 |  |
| 12 | -17.427 | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6195 | mm | 0.114 | printed | head of the table |
| f_2 | focal length | position 2 | 36.5594 | mm | 0.146 | printed | head of the table |
| magnification_1 | magnification, with sign | position 1 | -0.112 |  | 0.000448 | printed | table |
| magnification_2 | magnification, with sign | position 2 | -0.1471 |  | 0.000588 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification of each
  position.
- Paper, first group and sensor stay in place, says the text. Calculated from the rounded
  magnifications, the distance from paper to sensor is 329.4 and 335.2 mm in the two positions.
- The focal lengths agree with the printed ones to six digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 4 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.69979 is the glass with 1.69680 at the
  d line.
