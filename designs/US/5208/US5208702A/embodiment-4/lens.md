# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-4
- source: US5208702A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements and 1 aspheric surface. The focal length is 1 mm, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.0021 | 0.2726 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.6353 | 0.6849 | air |  |
| 3 | 2.7716 | 0.7783 | 1.7859 / 44.18 | element 2 |
| 4 | -1.6567 | 0.0841 | air |  |
| 5 | infinity | 1.1435 | air | stop |
| 6 | 5.9253 | 0.7891 | 1.60311 / 60.7 | element 3 |
| 7 | -0.8411 | 0.1979 | 1.84666 / 23.78 | element 4 |
| 8 | -1.7267 | 0.9616 | air |  |
| 9 | 3.6657 | 0.4967 | 1.72916 / 54.68 | element 5 |
| 10 | infinity | 0.9085 | 1.54814 / 45.78 |  |
| 11 | infinity | 0.2423 | 1.52287 / 59.89 |  |
| 12 | infinity | -0.09845148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 6.9964E-03 | 4.505E-02 | 1.4542E-02 | -2.2317E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 0.9994 for the height of the image and a full field of 120 degrees. At 60
  degrees the calculated height is 1.0567 for an object at infinity; at 57 degrees it is 1.000, as
  printed. So do embodiments 1, 3, 4 and 10, and embodiment 2 at 70 degrees. So the lens was
  probably calculated for a full field of 114 degrees, and the table is right. The height is not
  compared.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
