# Infrared zoom lens, 4 elements, 14.03 to 55.98 mm

- lens: US8643944B2/embodiment-6
- source: US8643944B2
- example: Embodiment 6, in text.md
- type: infrared zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: germanium
- configurations: 2
- object: infinity
- focal_length_mm: 14.03 to 55.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10.6
- reading: AI

## Description

An infrared zoom lens by Tamron Co., Ltd from the patent "Infrared zooming lens". It has 4 elements
and six aspheric surfaces. The focal length is 14.03 to 55.98 mm. The table gives 2 positions.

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
| 1 | 14.03 | 12.081 | 30.889 | 15.605 | 1.982 | 17.996 |
| 2 | 55.98 | 30.974 | 11.996 | 16.016 | 1.571 | 17.996 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81 | 5 | 4.0032 | element 1 |
| 2 | 158.1946 | d2 | air | asphere |
| 3 | -557.5081 | 2 | 4.0032 | element 2, asphere |
| 4 | 41.2942 | d4 | air | asphere |
| 5 | 23.2701 | 3 | 4.0032 | element 3, stop, asphere |
| 6 | 26.866 | d6 | air | asphere |
| 7 | 49 | 3 | 4.0032 | element 4 |
| 8 | 127.0103 | d8 | air | asphere |
| 9 | infinity | 1 | 4.0032 | plane plate, window of the detector |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -4.2575 | 1.82507E-07 | 9.3197E-12 |
| 3 | 99.9996 | -5.72079E-05 | 3.30036E-07 |
| 4 | 8.713 | -8.24073E-05 | 3.02849E-07 |
| 5 | -4.5518 | 3.99116E-05 | -3.12325E-07 |
| 6 | 2.4914 | -1.85825E-05 | -4.18752E-07 |
| 8 | 80.1133 | 1.10403E-06 | -3.22377E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.03 | mm | 0.02 | printed | tables of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55.98 | mm | 0.02 | printed | tables of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 17.996 | mm | 0.03 | printed | tables of Embodiment 6 in text.md |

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
