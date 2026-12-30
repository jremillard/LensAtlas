# Miniature camera lens, 6 elements, 2.95 mm, f/1.76

- lens: US11586015B2/embodiment-3
- source: US11586015B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.76
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.95 mm at f/1.76, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | 0.25 | 1.6504 / 21.47 | 1 in the patent, element 1, asphere |
| 3 | 23.652 | 0.025 | air | 2 in the patent, asphere |
| 4 | 1.9 | 0.664 | 1.54401 / 55.91 | 3 in the patent, element 2, asphere |
| 5 | -2.8 | 0.025 | air | 4 in the patent, asphere |
| 6 | 2.819 | 0.21 | 1.6504 / 21.47 | 5 in the patent, element 3, asphere |
| 7 | 1.269 | 0.424 | air | 6 in the patent, asphere |
| 8 | 37.501 | 0.301 | 1.61444 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 21.478 | 0.159 | air | 8 in the patent, asphere |
| 10 | -6.593 | 0.489 | 1.54401 / 55.91 | 9 in the patent, element 5 |
| 11 | -1.065 | 0.301 | air | 10 in the patent, asphere |
| 12 | 2.461 | 0.34 | 1.5348 / 55.71 | 11 in the patent, element 6, asphere |
| 13 | 0.775 | 0.412 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.45 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.1594326 | 0.102029578 | 0.274633818 | -1.31769106 | 3.03391766 | -3.95992108 | 2.9562227 | -1.19288565 | 0.20136826 |
| 3 | 0 | -0.70480677 | 3.37942519 | -12.271402 | 30.700912 | -49.5310983 | 49.0524779 | -26.9475712 | 5.23673011 |  |
| 4 | -4.79165607 | -0.58338622 | 3.89758811 | -16.8240139 | 50.692524 | -107.463566 | 156.048015 | -147.796967 | 82.0831403 | -20.274749 |
| 5 | 2.34301052 | 0.112268061 | -1.01693249 | 3.22970605 | -6.60856209 | 8.94006738 | -7.9414022 | 4.1954644 | -1.00939748 |  |
| 6 | -98.9449255 | 0.229483454 | -2.44622768 | 9.60896995 | -24.3491879 | 47.0177542 | -62.2508146 | 53.8311519 | -26.9075637 | 5.8418333 |
| 7 | -3.19764536 | -0.26462945 | 0.708083997 | -2.35062614 | 6.84124129 | -12.2767522 | 12.758298 | -6.97983309 | 1.49800914 | 0.023483739 |
| 8 | 0 | -0.18326551 | 0.603328603 | -2.87006608 | 9.40609804 | -20.6084543 | 29.5999303 | -26.804514 | 14.0127885 | -3.23285377 |
| 9 | -1.76527296 | -0.21246482 | 0.381465005 | -1.01998363 | 2.02113194 | -3.21474974 | 4.21331717 | -3.68479779 | 1.93029247 | -0.4398883 |
| 11 | -6.38794849 | -0.25726278 | 0.550212252 | -0.79331071 | 0.842440155 | -0.45868595 | 0.060556208 | 0.048550651 | -0.0217377 | 0.002694539 |
| 12 | -1.6583674 | -0.45671332 | 0.430877666 | -0.32242053 | 0.183114531 | -0.06789434 | 0.015392885 | -0.00200883 | 0.000131866 | -2.93e-06 |
| 13 | -3.83009592 | -0.25625008 | 0.269941086 | -0.20985113 | 0.113382447 | -0.04163585 | 0.010068245 | -0.00151707 | 0.000128147 | -4.62e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.05 in front of the first lens
  surface. It is surface 1 here, so every lens surface has a number that is higher by one than in
  the patent.
- In Table 6 the row of the 8th order is headed D, like the next one; it is read as C.
