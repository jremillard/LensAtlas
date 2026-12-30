# Zoom lens, 10 elements, 5.3 to 30.74 mm

- lens: US5424869A/embodiment-2
- source: US5424869A
- example: Tables 4, 5 and 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 30.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 5.3 to 30.74 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | not given | 1 | 14.76 | 3.967 | 3.439 | 3 |
| 2 | 19.14 | not given | 10.52 | 5.24 | 1.71 | 5.698 | 3 |
| 3 | 30.74 | not given | 13.16 | 2.6 | 2.688 | 4.719 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.58 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 17.11 | 4.92 | 1.5168 / 64.2 | element 2 |
| 3 | -104.81 | 0.25 | air |  |
| 4 | 13.61 | 2.83 | 1.492 / 56 | element 3 |
| 5 | 31.98 | d5 | air | asphere |
| 6 | 38.13 | 1.3 | 1.492 / 56 | element 4 |
| 7 | 4.455 | 2.96 | air | asphere |
| 8 | -9.18 | 0.7 | 1.72342 / 38 | element 5 |
| 9 | 5.56 | 2.42 | 1.84666 / 23.8 | element 6 |
| 10 | 237.4 | d10 | air |  |
| 11 | 9.88 | 2.26 | 1.492 / 56 | element 7 |
| 12 | -25.07 | d12 | air | asphere |
| 13 | 13.27 | 0.7 | 1.84666 / 23.8 | element 8 |
| 14 | 5.89 | 3.2 | 1.58913 / 61.3 | element 9 |
| 15 | -15.62 | d15 | air |  |
| 16 | infinity | 4.6 | 1.5168 / 64.2 | element 10 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.9E-07 | -1.38E-08 | 5.91E-11 | 0 |
| 7 | 0 | -1.7E-04 | 4.43E-05 | -5.7E-06 | 3.1E-07 |
| 12 | 0 | 3.9E-04 | -2.95E-06 | 1.14E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Tables 4, 5 and 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 3 | mm | 0.02 | printed | Tables 4, 5 and 6 in text.md |
| f_2 | focal length | position 2 | 19.14 | mm | 0.0766 | printed | Tables 4, 5 and 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 3 | mm | 0.02 | printed | Tables 4, 5 and 6 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Tables 4, 5 and 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3 | mm | 0.02 | printed | Tables 4, 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two powers of ten in table 4 are misprints: the r^10 term of surface 7 is printed as +3.1 x 10^-6,
  used here +3.1 x 10^-7; the r^6 term of surface 12 is printed as -2.95 x 10^-5, used here -2.95 x
  10^-6. As printed, light on the axis misses the focus by up to 2.6 mm at f/2; with the changes it
  stays within 0.02 mm at all three positions.
- The patent prints no F-number, field or stop position (it only says that there is a diaphragm
  between the second and the third group).
- The table was read by an AI from the text of the patent and traced before it was taken.
