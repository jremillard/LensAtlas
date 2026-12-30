# Magnifying endoscope objective, 10 elements

- lens: US7764437B2/example-3
- source: US7764437B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujinon Corporation from the patent "Objective lens for
endoscope". It has 10 elements and two aspheric surfaces. Its lens groups move from the usual view
to a magnified view of a near object. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. K in the table is one less.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 | d8 | d10 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.6858 | 0.7322 | 0.1867 | 0.1121 | 1.0764 | 0.5203 | 0.6725 |
| 2 | 2.989 | 0.4382 | 0.4807 | 0.8827 | 0.3058 | 0.5203 | 0.6725 |
| 3 | 1.6066 | 0.4382 | 0.4807 | 0.8827 | 0.3058 | 0.0776 | 1.1152 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2989 | 1.883 / 40.8 | element 1 |
| 2 | 0.7807 | 1.0028 | air |  |
| 3 | -4.1039 | 0.2615 | 1.883 / 40.8 | element 2 |
| 4 | 0.9127 | 0.7174 | 1.53172 / 48.9 | element 3 |
| 5 | -1.3021 | d5 | air |  |
| 6 | 3.2132 | 0.4857 | 1.48749 / 70.2 | element 4 |
| 7 | -1.4993 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 0.2242 | 1.883 / 40.8 | element 5 |
| 10 | 1.8768 | d10 | air |  |
| 11 | 1.7583 | 0.7473 | 1.43425 / 95 | element 6, asphere |
| 12 | -2.4348 | 0.0747 | air | asphere |
| 13 | 2.7944 | 0.8892 | 1.6727 / 32.1 | element 7 |
| 14 | -0.9632 | 0.2615 | 1.883 / 40.8 | element 8 |
| 15 | 2.0152 | d15 | air |  |
| 16 | 1.6057 | 0.9789 | 1.603 / 65.5 | element 9 |
| 17 | -1.5765 | 0.2615 | 1.84666 / 23.8 | element 10 |
| 18 | -2687.0228 | d18 | air |  |
| 19 | infinity | 2.0923 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.0375 | air |  |
| 21 | infinity | 0.2242 | 1.51633 / 64.1 | plane plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.0002 | -6.9088E-02 | 6.6822E-02 | -1.1525E-01 |
| 12 | 0.0001 | -6.7675E-02 | 3.8385E-02 | -1.0546E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1 | -0.0884 |  | 0.004 | printed | Table 3 in text.md |
| magnification_2 | lateral magnification | position 2 | -0.4342 |  | 0.004 | printed | Table 3 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.7334 |  | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints no focal length and no f-number.
- The formula of the aspheric surface is only a picture in the patent. K near 1 (0.9983 to 1.0001)
  is read as 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
