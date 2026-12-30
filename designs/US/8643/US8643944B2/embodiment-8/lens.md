# Infrared zoom lens, 5 elements, 14.045 to 39.99 mm

- lens: US8643944B2/embodiment-8
- source: US8643944B2
- example: Embodiment 8, in text.md
- type: infrared zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 14.045 to 39.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 5 elements
and four aspheric surfaces. The focal length is 14.045 to 39.99 mm. The table gives 2 positions.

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

| position | focal length | d2 | d4 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 14.045 | 11.004 | 29.092 | 16.377 | 1.5504 | 17.993 |
| 2 | 39.99 | 25.738 | 14.358 | 16.265 | 1.662 | 17.993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81 | 5 | 4.0032 | element 1 |
| 2 | 168.1718 | d2 | air | asphere |
| 3 | -120.5946 | 2 | 4.0032 | element 2, asphere |
| 4 | 61.0847 | d4 | air | asphere |
| 5 | 33.6303 | 1.5 | 4.0032 | element 3, stop |
| 6 | 74.7907 | 1.1002 | air |  |
| 7 | -142.3941 | 1.5 | 4.0032 | element 4 |
| 8 | 485.658 | d8 | air |  |
| 9 | 49 | 3 | 4.0032 | element 5 |
| 10 | 151.2012 | d10 | air | asphere |
| 11 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -24.2387 | 6.75847E-07 | -1.45178E-10 |
| 3 | 52.3315 | -1.5132E-05 | 1.85392E-07 |
| 4 | 22.4166 | -3.63164E-05 | 1.44214E-07 |
| 10 | 100.0693 | 2.03354E-06 | -1.72085E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.045 | mm | 0.03 | printed | tables of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 39.99 | mm | 0.02 | printed | tables of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 17.993 | mm | 0.03 | printed | tables of Embodiment 8 in text.md |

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
