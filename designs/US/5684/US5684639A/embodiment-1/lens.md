# Zoom lens, 10 elements, 28.9587 to 80.5989 mm, f/3.29 to 6.8

- lens: US5684639A/embodiment-1
- source: US5684639A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 28.9587 to 80.5989
- f_number: 3.29 to 6.8
- half_field_deg: 37.41 to 14.795
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focusing on close range". It
has 10 elements and 1 aspheric surface. The focal length is 28.9587 to 80.5989 mm at f/3.29 to 6.8,
with a half field of 37.41 to 14.795 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d4 | d7 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9587 | not given | infinity | 3.29 | 37.41 | 19.6515 | 1.664 | 1.408 | 8.2689 | 12.2343 |
| 2 | 44.8513 | not given | infinity | 4.38 | 25.505 | 9.7382 | 2.048 | 1.024 | 4.7129 | 26.1863 |
| 3 | 80.5989 | not given | infinity | 6.8 | 14.795 | 1.28 | 2.432 | 0.64 | 2.432 | 52.3914 |
| 4 | not given | -0.03333 | 859.102 | not given | not given | 19.6515 | 1.1767 | 1.8953 | 8.2689 | 12.2343 |
| 5 | not given | -0.03333 | 1342.41 | not given | not given | 9.7382 | 1.5647 | 1.5073 | 4.7129 | 26.1863 |
| 6 | not given | -0.03333 | 2423.58 | not given | not given | 1.28 | 2.0049 | 1.0671 | 2.432 | 52.3914 |
| 7 | not given | not given | 920.075 | not given | not given | 19.6515 | 1.2085 | 1.8635 | 8.2689 | 12.2343 |
| 8 | not given | not given | 919.451 | not given | not given | 9.7382 | 1.3445 | 1.7275 | 4.7129 | 26.1863 |
| 9 | not given | not given | 904.05 | not given | not given | 1.28 | 1.2876 | 1.7844 | 2.432 | 52.3914 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.449 | 1.408 | 1.84042 / 43.35 | element 1 |
| 2 | 20.206 | 3.712 | air |  |
| 3 | 24.4369 | 3.84 | 1.80458 / 25.35 | element 2 |
| 4 | 57.3825 | d4 | air |  |
| 5 | 28.1052 | 5.248 | 1.6228 / 57.03 | element 3 |
| 6 | -25.5686 | 1.024 | 1.86074 / 23.01 | element 4 |
| 7 | -42.6517 | d7 | air |  |
| 8 | infinity | 0 | air | second diaphragm |
| 9 | 13.9771 | 2.944 | 1.67025 / 57.53 | element 5 |
| 10 | 327.2562 | 0.512 | air |  |
| 11 | -85.7362 | 1.024 | 1.84042 / 43.35 | element 6 |
| 12 | 14.3631 | 0.896 | air |  |
| 13 | 30.9573 | 4.864 | 1.60311 / 60.64 | element 7, asphere |
| 14 | -41.5855 | d14 | air |  |
| 15 | infinity | 2.816 | air | stop |
| 16 | -213.9843 | 1.152 | 1.77279 / 49.45 | element 8 |
| 17 | 39.4519 | d17 | air |  |
| 18 | -793.4605 | 3.328 | 1.61293 / 36.98 | element 9 |
| 19 | -21.9941 | 2.56 | air |  |
| 20 | -12.9057 | 1.28 | 1.77279 / 49.45 | element 10 |
| 21 | -32.0379 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.04756E-06 | 1.56802E-07 | -2.21107E-09 | 2.10253E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9587 | mm | 0.116 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.2343 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 44.8513 | mm | 0.179 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.1863 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 80.5989 | mm | 0.322 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.3914 | mm | 0.05 | printed | Embodiment 1 in text.md |
| magnification_4 | magnification | position 4 | -0.03333 |  | 0.0002 | printed | Embodiment 1 in text.md |
| magnification_5 | magnification | position 5 | -0.03333 |  | 0.0002 | printed | Embodiment 1 in text.md |
| magnification_6 | magnification | position 6 | -0.03333 |  | 0.0002 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The movement for 1 m at the longest focal length is printed as 1.4444. Used here: 1.1444. Then the
  object is 999.8 mm from the film; as printed it would be 812 mm.
- Positions 4 to 6 are the near settings for a magnification of -1/30, positions 7 to 9 those for an
  object 1 m in front of the film. The patent prints how far the third group moves toward the
  object. The object distances are calculated from the printed image distance; the magnification of
  -1/30 and the 1 m (999.9, 999.8 and 999.8 mm) then follow.
- Three misprints are corrected. The radius of surface 3 is printed as 24.4639, used 24.4369 (two
  digits exchanged). The radius of surface 7 is printed as -41.6517, used -42.6517. The index of the
  lens at surface 13 is printed as 1.63011, used 1.60311, which is the glass with the printed Abbe
  number 60.64. Each one alone gives the printed focal length of its group to 5 digits: -37.8266,
  31.1479 and 61.6240 mm. Then the focal lengths and image distances of the whole lens follow at all
  three positions; as printed they are 10 to 18 % off.
- The Abbe number of the lens at surface 3 is printed as "25350". Used here: 25.35.
- Surface 8 is a second diaphragm, which only limits the light of the group behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
