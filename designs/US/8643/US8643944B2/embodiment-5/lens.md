# Infrared zoom lens, 4 elements, 14.03 to 39.96 mm

- lens: US8643944B2/embodiment-5
- source: US8643944B2
- example: Embodiment 5, in text.md
- type: infrared zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 14.03 to 39.96
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 4 elements
and six aspheric surfaces. The focal length is 14.03 to 39.96 mm. The table gives 2 positions.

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
| 1 | 14.03 | 7.031 | 25.682 | 14.922 | 1.538 | 17.992 |
| 2 | 39.96 | 20.72 | 11.992 | 14.925 | 1.536 | 17.992 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81 | 5 | 4.0032 | element 1 |
| 2 | 206.6764 | d2 | air | asphere |
| 3 | -121.4551 | 2 | 4.0032 | element 2, asphere |
| 4 | 55.3578 | d4 | air | asphere |
| 5 | 25.9574 | 3 | 4.0032 | element 3, stop, asphere |
| 6 | 32.1012 | d6 | air | asphere |
| 7 | 49 | 3 | 4.0032 | element 4 |
| 8 | 130.7745 | d8 | air | asphere |
| 9 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -100.0105 | 1.50195E-06 | -8.31787E-10 |
| 3 | 100.0613 | -1.39398E-05 | 2.43275E-07 |
| 4 | -24.7708 | -1.21623E-05 | 2.17607E-07 |
| 5 | -8.8898 | 2.41128E-05 | -4.47147E-07 |
| 6 | -2.7871 | -3.65234E-05 | -2.84591E-07 |
| 8 | 100.0822 | 2.87785E-06 | -1.85662E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.03 | mm | 0.07 | printed | tables of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 17.992 | mm | 0.03 | printed | tables of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wavelength is not printed: the patent only says 3 to 5 or 8 to 12 micrometres. The index of
  germanium at 10.6 micrometres, 4.0032, is used; with it all printed focal lengths follow within
  0.1 % (embodiment 5: 0.4 %) and the image falls 0.02 mm behind the printed plane. With the index
  at 4 micrometres they are 0.8 % off.
- The column "0(EP)" is taken as 1 plus the usual conic constant, so 1 is subtracted here. Only then
  the axis rays meet in all embodiments, within about 0.02 mm at F/1.4 up to 85 % of the opening.
- The patent prints 55.98 mm for the second focal length. The table gives 39.96 mm, and the image
  stands still. 55.98 mm is the value of embodiment 6, so it is a misprint and is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
