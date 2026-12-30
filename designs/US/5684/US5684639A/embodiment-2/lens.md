# Zoom lens, 12 elements, 39.0812 to 154.3565 mm, f/3.9 to 10.04

- lens: US5684639A/embodiment-2
- source: US5684639A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 39.0812 to 154.3565
- f_number: 3.9 to 10.04
- half_field_deg: 29.48 to 7.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focusing on close range". It
has 12 elements and 1 aspheric surface. The focal length is 39.0812 to 154.3565 mm at f/3.9 to
10.04, with a half field of 29.48 to 7.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d3 | d9 | d11 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 39.0812 | not given | infinity | 3.9 | 29.48 | 2.1497 | 4.4376 | 4.159 | 17.9465 | 9.1422 |
| 2 | 75.5687 | not given | infinity | 6.22 | 15.485 | 12.6428 | 2.4494 | 6.1472 | 10.0271 | 30.9642 |
| 3 | 154.3565 | not given | infinity | 10.04 | 7.78 | 25.1795 | 1.264 | 7.3326 | 2.9123 | 70.6673 |
| 4 | not given | -0.03333 | 1123.79 | not given | not given | 2.1497 | 5.4871 | 3.1095 | 17.9465 | 9.1422 |
| 5 | not given | -0.03333 | 2189.52 | not given | not given | 12.6428 | 3.2375 | 5.3591 | 10.0271 | 30.9642 |
| 6 | not given | -0.03333 | 4493.82 | not given | not given | 25.1795 | 1.9547 | 6.6419 | 2.9123 | 70.6673 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.9153 | 4.048 | 1.48749 / 70.41 | element 1 |
| 2 | -41.679 | 1.392 | 1.86074 / 23.01 | element 2 |
| 3 | -63.976 | d3 | air |  |
| 4 | -45.4062 | 1.139 | 1.79668 / 45.37 | element 3 |
| 5 | 22.0493 | 0.886 | air |  |
| 6 | 18.6251 | 3.163 | 1.78472 / 25.8 | element 4 |
| 7 | -1821.6338 | 1.012 | air |  |
| 8 | -19.25 | 1.139 | 1.79668 / 45.37 | element 5 |
| 9 | -76.9025 | d9 | air |  |
| 10 | 286.901 | 2.151 | 1.5168 / 64.1 | element 6 |
| 11 | -20.7474 | d11 | air |  |
| 12 | infinity | 2.277 | air | stop |
| 13 | -44.8063 | 1.265 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.1809 | 0.38 | air |  |
| 15 | 25.2665 | 5.06 | 1.48749 / 70.41 | element 8 |
| 16 | -15.9045 | 1.265 | 1.86074 / 23.01 | element 9 |
| 17 | -24.9542 | d17 | air |  |
| 18 | -62.6021 | 3.163 | 1.80458 / 25.5 | element 10 |
| 19 | -23.2612 | 0.253 | air |  |
| 20 | -76.7389 | 1.265 | 1.79668 / 45.37 | element 11 |
| 21 | -3485.2922 | 4.301 | air |  |
| 22 | -15.1395 | 1.518 | 1.77279 / 49.45 | element 12 |
| 23 | -626.9579 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.0941E-05 | -3.9812E-08 | -1.5955E-09 | 9.5746E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0812 | mm | 0.156 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1422 | mm | 0.05 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.5687 | mm | 0.302 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.9642 | mm | 0.05 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 154.3565 | mm | 0.617 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.6673 | mm | 0.05 | printed | Embodiment 2 in text.md |
| magnification_4 | magnification | position 4 | -0.03333 |  | 0.0002 | printed | Embodiment 2 in text.md |
| magnification_5 | magnification | position 5 | -0.03333 |  | 0.0002 | printed | Embodiment 2 in text.md |
| magnification_6 | magnification | position 6 | -0.03333 |  | 0.0002 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 4 to 6 are the near settings for a magnification of -1/30. The patent prints how far the
  third group moves and calls a movement toward the object positive. Used here: toward the film.
  Then the magnification comes out as -0.0333 at all three positions; in the other direction there
  is no such object distance. The object distances are calculated from the printed image distance.
- Three misprints are corrected. The radius of surface 15 is printed as 25.3665, used 25.2665. The
  thickness d1 is printed as 4.148, used 4.048. The radius of surface 20 is printed as "-76.7.89",
  used -76.7389. With them the printed focal lengths of the groups follow to 5 digits (90.6177,
  37.6813 and -28.2563 mm), and so do the focal lengths and image distances of the whole lens at all
  three positions, which are 1 % off as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
