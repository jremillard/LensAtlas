# Projection zoom lens, 10 elements, 16.5 to 26.42 mm, f/2.2 to 2.76

- lens: US7400455B2/embodiment-1
- source: US7400455B2
- example: Zoom lens system 10, in text.md
- type: projection zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.5 to 26.42
- f_number: 2.2 to 2.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Nittoh Kogaku K.K. from the patent "Zoom lens system and display
apparatus". It has 10 elements and three aspheric surfaces. The focal length is 16.5 to 26.42 mm at
f/2.2 to 2.76. The table runs from the screen to the light valve. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d10 | d19 |
|---|---|---|---|---|
| 1 | 16.5 | 2.2 | 19.74 | 33.53 |
| 2 | 26.42 | 2.76 | 2.25 | 46.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.2 | 5.2 | 1.51805 / 64.14 | element 1 |
| 2 | 664.65 | 0.2 | air |  |
| 3 | 35.87 | 2 | 1.74641 / 49.34 | element 2 |
| 4 | 15.28 | 5.9 | air |  |
| 5 | 42.27 | 1.8 | 1.51805 / 64.14 | element 3 |
| 6 | 16.46 | 11.2 | air | asphere |
| 7 | -21.37 | 1.4 | 1.48898 / 70.24 | element 4 |
| 8 | -35.3 | 0.5 | air |  |
| 9 | 40.21 | 2.9 | 1.85415 / 23.78 | element 5 |
| 10 | 66 | d10 | air |  |
| 11 | 36.09 | 4.2 | 1.67305 / 47.23 | element 6 |
| 12 | -408.92 | 8.95 | air |  |
| 13 | 30.57 | 3.6 | 1.48898 / 70.24 | element 7 |
| 14 | 104.04 | 1.8 | air |  |
| 15 | -41.55 | 4.3 | 1.48898 / 70.24 | element 8 |
| 16 | -16.56 | 1.4 | 1.81185 / 25.42 | element 9 |
| 17 | -44.45 | 2.3 | air |  |
| 18 | -134.41 | 5 | 1.51805 / 64.14 | element 10, asphere |
| 19 | -18.69 | d19 | air | asphere |
| 20 | infinity | 3 | 1.48898 / 70.24 | plane plate, filter |
| 21 | infinity | 0.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.52E-05 | -9.1337E-08 | 6.7392E-11 | -1.8826E-12 |
| 18 | 0 | -4.2356E-05 | -1.5996E-07 | 1.0255E-09 | -1.1181E-11 |
| 19 | 0 | -3.7755E-06 | -1.2353E-07 | 9.1034E-10 | -8.5339E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.01 | printed | table of the zoom lens system 10 in text.md |
| f_2 | focal length | position 2 | 26.42 | mm | 0.01 | printed | table of the zoom lens system 10 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 0.48 | mm | 0.06 | printed | table of the zoom lens system 10 in text.md |
| f1 | focal length of surfaces 1 to 10, the first group |  | -24.317 | mm | 0.002 | printed | table of the zoom lens system 10 in text.md |
| f2 | focal length of surfaces 11 to 19, the second group |  | 31.613 | mm | 0.002 | printed | table of the zoom lens system 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. With an object at infinity the paraxial focus lies 0.05
  mm in front of the printed image plane in the first position and 0.36 mm in front of it in the
  second. A near screen moves it toward the plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
