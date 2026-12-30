# Magnifying endoscope objective, 10 elements

- lens: US7764437B2/example-4
- source: US7764437B2
- example: Example 4, in text.md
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

| position | object distance | d8 | d10 | d15 | d18 |
|---|---|---|---|---|---|
| 1 | 9.7431 | 0.1022 | 1.1709 | 0.4612 | 0.6132 |
| 2 | 2.7253 | 0.9801 | 0.293 | 0.4612 | 0.6132 |
| 3 | 1.4649 | 0.9801 | 0.293 | 0.0706 | 1.0038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2725 | 1.883 / 40.8 | element 1 |
| 2 | 0.6916 | 0.981 | air |  |
| 3 | 4.3863 | 0.2385 | 1.83481 / 42.7 | element 2 |
| 4 | 0.8598 | 0.6541 | 1.48749 / 70.2 | element 3 |
| 5 | -1.8 | 0.6675 | air |  |
| 6 | 5.2687 | 0.4429 | 1.48749 / 70.2 | element 4 |
| 7 | -1.3362 | 0.1703 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 0.2044 | 1.883 / 40.8 | element 5 |
| 10 | 2.0063 | d10 | air |  |
| 11 | 1.3925 | 0.6813 | 1.43425 / 95 | element 6, asphere |
| 12 | 26.1064 | 0.0681 | air | asphere |
| 13 | 1.6512 | 0.8108 | 1.6398 / 34.5 | element 7 |
| 14 | -0.8347 | 0.2385 | 1.883 / 40.8 | element 8 |
| 15 | 2.3662 | d15 | air |  |
| 16 | 1.3748 | 0.8926 | 1.56907 / 71.3 | element 9 |
| 17 | -1.4637 | 0.2385 | 1.84666 / 23.8 | element 10 |
| 18 | infinity | d18 | air |  |
| 19 | infinity | 1.9077 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.0341 | air |  |
| 21 | infinity | 0.2044 | 1.51633 / 64.1 | plane plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.0017 | -3.9683E-02 | 1.8236E-01 | -6.4698E-02 |
| 12 | 0.0001 | -3.4127E-02 | 1.1702E-01 | -1.0082E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1 | -0.097 |  | 0.004 | printed | Table 4 in text.md |
| magnification_2 | lateral magnification | position 2 | -0.4262 |  | 0.004 | printed | Table 4 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.7115 |  | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints no focal length and no f-number.
- The formula of the aspheric surface is only a picture in the patent. K near 1 (0.9983 to 1.0001)
  is read as 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
