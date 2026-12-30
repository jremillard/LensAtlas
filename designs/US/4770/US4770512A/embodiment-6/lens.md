# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-6
- source: US4770512A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio wide-angle
photographic lens system". It has 11 elements and one aspheric surface. The focal length is 100 mm
at f/1.4, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.3516 | 10.7087 | 1.6583 / 57.33 | element 1 |
| 2 | 96.0618 | 44.6414 | air |  |
| 3 | 1481.0757 | 21.4279 | 1.60311 / 60.7 | element 2 |
| 4 | -294.331 | 11.0711 | air |  |
| 5 | 295.2622 | 13.571 | 1.80518 / 25.43 | element 3 |
| 6 | -1769.0704 | 3.5713 | air |  |
| 7 | -612.1743 | 5.8927 | 1.66998 / 39.32 | element 4 |
| 8 | 97.1792 | 27.5423 | air |  |
| 9 | 92.9771 | 26.2492 | 1.816 / 46.62 | element 5 |
| 10 | -255.1264 | 0.5532 | air |  |
| 11 | -1723.6643 | 5.4713 | 1.58904 / 53.2 | element 6 |
| 12 | 126.1655 | 14.0024 | air |  |
| 13 | infinity | 18.8208 | air | stop |
| 14 | -75.8547 | 7.8569 | 1.50137 / 56.4 | element 7 |
| 15 | -160.7198 | 1.0714 | 1.49216 / 57.5 | element 8 |
| 16 | -101.9118 | 8.214 | air | asphere |
| 17 | -82.697 | 5.357 | 1.84666 / 23.88 | element 9 |
| 18 | 254.9063 | 27.142 | 1.7725 / 49.66 | element 10 |
| 19 | -89.1108 | 0.3571 | air |  |
| 20 | 3033.6362 | 17.8566 | 1.816 / 46.62 | element 11 |
| 21 | -125.5618 | 134.281335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 9.1718E-07 | 1.2071E-10 | 5.6621E-15 | 1.6151E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -995.402 | mm | 7.96 | printed | lens table of Embodiment 6 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -253.526 | mm | 2.03 | printed | lens table of Embodiment 6 in text.md |
| f_IIp | focal length of the positive part of the second lens group | surfaces 9 and 10 | 86.438 | mm | 0.35 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Printed index of element 1: 1.6483. Used: 1.6583. With the printed one the front groups have focal
  lengths of -1048.8 and -257.4 mm instead of the printed -995.402 and -253.526 mm. With the changed
  one these two and the focal length of the lens agree within 0.001 %.
- The text names 1.0711 mm for the space after surface 4 at infinity, the table 11.0711 mm. The
  number of the table gives the printed focal length.
- Surfaces 15 and 16 are a thin plastic layer on the glass lens.
- For a near object, magnification 1/7.1, the space after surface 4 grows. The text says from 1.0711
  to 2.143 mm. If the first number has lost a digit like that, the second may have too, so this
  position is not filed.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
