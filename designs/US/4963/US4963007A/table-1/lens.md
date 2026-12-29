# Projection television lens fully corrected for color, 6 lenses, f = 99 mm

- lens: US4963007A/table-1
- source: US4963007A
- example: Table I, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.0
- f_number: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1178 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.7613 | 20 | 1.49354 / 57.34 | asphere |
| 2 | -669.9136 | 4.6902 | air | asphere |
| 3 | -116.8472 | 7 | 1.59495 / 30.7 |  |
| 4 | 1056.402 | 23.6442 | air | asphere |
| 5 | 70.9138 | 28 | 1.64128 / 55.19 |  |
| 6 | -124.5127 | 0.5 | air |  |
| 7 | -105.1656 | 8.23 | 1.59495 / 30.7 | asphere |
| 8 | -269.9804 | 55.3717 | air | asphere |
| 9 | -59.4288 | 5.75 | 1.49354 / 57.34 | asphere |
| 10 | -58 | 8 | 1.429 / 50 |  |
| 11 | infinity | 5.75 | 1.537 / 50 |  |
| 12 | infinity | -0.0002 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.3258 | -4.2555E-07 | -4.9543E-10 | 2.648E-13 | -2.0345E-16 | 6.1635E-20 | -1.2486E-23 |
| 2 | 0 | -5.2887E-07 | -2.3905E-10 | 6.0365E-14 | 6.6225E-17 | -5.4544E-20 | 1.1586E-23 |
| 4 | 0 | -2.2688E-08 | 1.8679E-11 | -5.2303E-14 | -2.0711E-17 | 9.08E-21 | -1.5468E-24 |
| 7 | 0 | -2.0618E-07 | 7.8774E-10 | -4.2344E-13 | 1.1201E-16 | -2.4723E-20 | 3.9342E-24 |
| 8 | 0 | 7.7243E-07 | 6.852E-10 | -2.1054E-14 | -1.5621E-16 | 5.4388E-20 | -7.0704E-24 |
| 9 | 0 | -1.9224E-06 | 1.0054E-10 | -5.1595E-14 | 7.0329E-17 | 5.1214E-20 | -4.2912E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99 | mm | 0.396 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives one conic constant for Tables I to III, 1.3258, without the surface. It is taken
  for surface 1, as in the sister patent US4900139A. The light on the axis then meets within 1 mm.
- The indices of the table are for green light (e line, 546 nm), the main color of the picture tube.
- The last printed thickness is almost zero: the picture lies on the inside of the glass plate of
  the tube. The distance of the screen is not printed. It is calculated so that the paraxial image
  lies on the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
