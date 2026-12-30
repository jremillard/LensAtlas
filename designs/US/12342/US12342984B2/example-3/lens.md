# Endoscope objective, 6 elements, 1.702 to 1.728 mm

- lens: US12342984B2/example-3
- source: US12342984B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.702 to 1.728
- f_number: not given
- half_field_deg: 43.1525 to 42.313
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, image
pickup apparatus, and endoscope". It has 6 elements and three aspheric surfaces. The focal length is
1.702 to 1.728 mm, with a half field of 43.1525 to 42.313 degrees. A lens group inside moves to
focus from far to near. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | object distance | d2 | d11 |
|---|---|---|---|---|---|
| 1 | 1.702 | 43.1525 | 70 | 0.4698 | 0.3495 |
| 2 | 1.715 | 42.728 | 40 | 0.39946 | 0.41984 |
| 3 | 1.728 | 42.313 | 28 | 0.32941 | 0.48989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.77067 / 72.24 | plane plate |
| 2 | infinity | d2 | air |  |
| 3 | 3.274 | 0.4 | 1.59143 / 61.15 | element 1, asphere |
| 4 | 0.7051 | 0.4631 | air | asphere |
| 5 | 2.0148 | 0.514 | 1.92336 / 31.6 | element 2 |
| 6 | 2.8558 | 0.0748 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.4 | 1.51825 / 64.14 | plane plate |
| 9 | infinity | 0.0357 | air |  |
| 10 | infinity | 1.3335 | 1.68084 / 54.89 | element 3 |
| 11 | -1.4438 | d11 | air | asphere |
| 12 | infinity | 0.9315 | 1.71615 / 53.87 | element 4 |
| 13 | -2.0626 | 0.35 | 1.93429 / 18.9 | element 5 |
| 14 | -5.6045 | 0.5121 | air |  |
| 15 | 5.7205 | 0.8552 | 1.59143 / 61.14 | element 6 |
| 16 | infinity | 0.03 | air |  |
| 17 | infinity | 0.4 | 1.51825 / 64.14 | plane plate |
| 18 | infinity | 0.6627 | air |  |
| 19 | infinity | 0.4 | 1.51825 / 64.14 | plane plate |
| 20 | infinity | 0.02 | 1.5119 / 64.09 | plane plate |
| 21 | infinity | 0.4 | 1.61349 / 50.47 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 3.8508 | 1.57E-02 | -1.6576E-02 |
| 4 | -0.3652 | 5.92E-02 | 1.13E-01 |
| 11 | -0.9439 | -2.04E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.702 | mm | 0.004 | printed | Various data of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.715 | mm | 0.004 | printed | Various data of Example 3 in text.md |
| f_3 | focal length | position 3 | 1.728 | mm | 0.004 | printed | Various data of Example 3 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.4 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.4 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial image distance from the last surface of the table | position 3 | 0.4 | mm | 0.03 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index of the glasses at the e line (ne) and the Abbe number at the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
