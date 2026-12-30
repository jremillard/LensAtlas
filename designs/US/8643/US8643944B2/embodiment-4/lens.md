# Infrared zoom lens, 4 elements, 14.04 to 39.99 mm

- lens: US8643944B2/embodiment-4
- source: US8643944B2
- example: Embodiment 4, in text.md
- type: infrared zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 14.04 to 39.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 4 elements
and eight aspheric surfaces. The focal length is 14.04 to 39.99 mm. The table gives 2 positions.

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
| 1 | 14.04 | 7.301 | 43.869 | 17.313 | 2.085 | 18 |
| 2 | 39.99 | 28.696 | 22.483 | 18.399 | 0.999 | 18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.8085 | 6 | 4.0032 | element 1, asphere |
| 2 | 226.6959 | d2 | air | asphere |
| 3 | -367.6765 | 3 | 4.0032 | element 2, asphere |
| 4 | 76.9632 | d4 | air | asphere |
| 5 | 34.4767 | 4 | 4.0032 | element 3, stop, asphere |
| 6 | 41.0586 | d6 | air | asphere |
| 7 | 75.9689 | 3 | 4.0032 | element 4, asphere |
| 8 | 4791.8361 | d8 | air | asphere |
| 9 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.1838 | 2.75556E-07 | 9.8798E-12 | 0 | 0 |
| 2 | 1.4786 | 5.01545E-07 | -2.51984E-11 | 0 | 0 |
| 3 | -95.5812 | 1.37883E-06 | 1.84308E-08 | -2.83851E-11 | 0 |
| 4 | 7.1703 | -2.05051E-06 | 2.77221E-08 | -4.1847E-11 | 0 |
| 5 | -12.4441 | 7.56237E-06 | -2.62165E-07 | 5.85605E-10 | -4.08946E-12 |
| 6 | -14.6415 | -1.38618E-05 | -1.93711E-07 | -8.13217E-11 | 6.51028E-13 |
| 7 | -37.7911 | 8.23957E-06 | -1.68832E-07 | -1.6372E-10 | -1.18666E-13 |
| 8 | 99.282 | 2.79145E-06 | -1.83138E-07 | 8.70962E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.04 | mm | 0.02 | printed | tables of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 39.99 | mm | 0.02 | printed | tables of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.03 | printed | tables of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wavelength is not printed: the patent only says 3 to 5 or 8 to 12 micrometres. The index of
  germanium at 10.6 micrometres, 4.0032, is used; with it all printed focal lengths follow within
  0.1 % (embodiment 5: 0.4 %) and the image falls 0.02 mm behind the printed plane. With the index
  at 4 micrometres they are 0.8 % off.
- The column "0(EP)" is taken as 1 plus the usual conic constant, so 1 is subtracted here. Only then
  the axis rays meet in all embodiments, within about 0.02 mm at F/1.4 up to 85 % of the opening.
- The exponent of the A10 term of surface 5 is broken in the text ("-4.08946E-- 0"). Only -012
  focuses the axis rays (0.01 mm against 1.6 mm and more for the exponents next to it, at F/1.4, in
  both positions).
- The table was read by an AI from the text of the patent and traced before it was taken.
