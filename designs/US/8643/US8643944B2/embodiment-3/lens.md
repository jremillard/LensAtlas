# Infrared zoom lens, 4 elements, 14.08 to 39.99 mm

- lens: US8643944B2/embodiment-3
- source: US8643944B2
- example: Embodiment 3, in text.md
- type: infrared zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 14.08 to 39.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 4 elements
and five aspheric surfaces. The focal length is 14.08 to 39.99 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10600 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/2 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d4 | d6 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 14.08 | 10.706 | 31.224 | 15.628 | 1.411 | 17.996 |
| 2 | 39.99 | 28.286 | 13.645 | 15.623 | 1.416 | 17.996 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81 | 5 | 4.0032 | element 1 |
| 2 | 146.8796 | d2 | air |  |
| 3 | -116.9334 | 2 | 4.0032 | element 2, asphere |
| 4 | 83.538 | d4 | air | asphere |
| 5 | 29.9322 | 3 | 4.0032 | element 3, stop, asphere |
| 6 | 35.9505 | d6 | air | asphere |
| 7 | 49 | 3 | 4.0032 | element 4 |
| 8 | 157.5165 | d8 | air | asphere |
| 9 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 75.4793 | 2.32912E-05 | 7.25919E-08 |
| 4 | -100.0033 | 3.28211E-05 | 3.72487E-08 |
| 5 | -11.9064 | -8.83597E-06 | -4.1101E-07 |
| 6 | -1.4566 | -7.53352E-05 | -1.59835E-07 |
| 8 | 100.0658 | 3.21451E-06 | -8.01724E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.08 | mm | 0.07 | printed | tables of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 39.99 | mm | 0.02 | printed | tables of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 17.996 | mm | 0.03 | printed | tables of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wavelength is not printed: the patent only says 3 to 5 or 8 to 12 micrometres. The index of
  germanium at 10.6 micrometres, 4.0032, is used; with it all printed focal lengths follow within
  0.1 % (embodiment 5: 0.4 %) and the image falls 0.02 mm behind the printed plane. With the index
  at 4 micrometres they are 0.8 % off.
- The column "0(EP)" is taken as 1 plus the usual conic constant, so 1 is subtracted here. Only then
  the axis rays meet in all embodiments, within about 0.02 mm at F/1.4 up to 85 % of the opening.
- The table was read by an AI from the text of the patent and traced before it was taken.
