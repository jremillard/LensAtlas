# Infrared zoom lens, 4 elements, 35.01 to 100 mm

- lens: US8643944B2/embodiment-2
- source: US8643944B2
- example: Embodiment 2, in text.md
- type: infrared zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 35.01 to 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 4 elements
and six aspheric surfaces. The focal length is 35.01 to 100 mm. The table gives 2 positions.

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
| 1 | 35.01 | 12.5 | 63.036 | 51.58 | 8.819 | 18 |
| 2 | 100 | 65.536 | 10 | 54.574 | 5.8248 | 18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.4855 | 9 | 4.0032 | element 1 |
| 2 | 418.5663 | d2 | air | asphere |
| 3 | -240.7084 | 4.5 | 4.0032 | element 2, asphere |
| 4 | 430.2428 | d4 | air | asphere |
| 5 | 67.8117 | 7 | 4.0032 | element 3, stop, asphere |
| 6 | 92.1746 | d6 | air | asphere |
| 7 | 37.8153 | 5 | 4.0032 | element 4 |
| 8 | 44.8231 | d8 | air | asphere |
| 9 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 17.5449 | -3.13306E-08 | -2.42866E-12 | 0 |
| 3 | -100.0013 | 6.13608E-07 | -1.92476E-09 | 1.30313E-12 |
| 4 | 82.4977 | 1.26877E-06 | -2.48226E-09 | 1.49943E-12 |
| 5 | -2.1716 | 1.61863E-07 | 6.75443E-10 | -9.52129E-13 |
| 6 | 5.2011 | -1.52912E-06 | 6.19667E-10 | -1.65398E-12 |
| 8 | 0.2358 | 1.03673E-07 | 2.58085E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.01 | mm | 0.05 | printed | tables of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.05 | printed | tables of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.03 | printed | tables of Embodiment 2 in text.md |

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
