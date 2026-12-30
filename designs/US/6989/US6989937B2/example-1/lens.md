# Cinema projection lens with an aspheric plate, 60 mm, F/1.7

- lens: US6989937B2/example-1
- source: US6989937B2
- example: Exemplary embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.0
- f_number: 1.7
- wavelength_um: 0.5461
- reading: AI

## Description

A very bright lens for projecting films in the cinema, by Schneider. In front of a lens of the usual
kind (six elements) stands a flat plate with one aspheric side. It makes the high brightness
possible at low cost.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.99 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.518726/64.0 | asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 52.802 | 4.75 | 1.758441/52.1 |  |
| 4 | 358.253 | 2.38 | air |  |
| 5 | 38.971 | 5.94 | 1.758441/52.1 |  |
| 6 | 624.295 | 0.98 | air |  |
| 7 | -477.944 | 9.25 | 1.677654/31.9 |  |
| 8 | 23.153 | 7.7 | air |  |
| 9 | -28.314 | 2.47 | 1.677654/31.9 |  |
| 10 | 82.687 | 1.98 | air |  |
| 11 | -188.841 | 5.47 | 1.732350/54.5 |  |
| 12 | -37.095 | 0.1 | air |  |
| 13 | 63.875 | 7.68 | 1.732350/54.5 |  |
| 14 | -53.246 | 35.71732 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -9.3E-08 | 2E-10 | -3.5E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts the diaphragm 0.99 mm (first example) or 1.32 mm (second example) behind
  surface 4.
- Focal length: 60 is a rounded value of the text. The table gives 60.27.
- The table was read by an AI from the text of the patent and traced before it was taken.
