# Camera lens for phones, 5.98 mm, f/2.8

- lens: US7079330B2/embodiment
- source: US7079330B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of four plastic elements for small digital cameras. All eight surfaces are aspheric, and the
stop stands in front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2730343 | air | stop |
| 2 | 2.457711 | 1.536829 | 1.530 | asphere |
| 3 | -5.097966 | 0.393383 | air | asphere |
| 4 | -1.759531 | 0.7999754 | 1.585 | asphere |
| 5 | 113.5613 | 0.360614 | air | asphere |
| 6 | 3.363778 | 0.9950721 | 1.530 | asphere |
| 7 | 8.657823 | 0.3417318 | air | asphere |
| 8 | 3.737009 | 1.292685 | 1.585 | asphere |
| 9 | 4.097 | 0.3 | air | asphere |
| 10 | infinity | 1 | 1.523 | B270 cover glass |
| 11 | infinity | 0.7067018 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.6316775E-03 | -4.5773514E-03 | 3.7113681E-03 | -1.1628219E-03 |
| 3 | 0 | -1.5469874E-02 | -3.8408094E-03 | 8.1234202E-03 | -2.6166386E-03 |
| 4 | 0 | 3.95901E-02 | 1.55153E-02 | -2.2936988E-03 | 1.2468798E-04 |
| 5 | 0 | 1.5972376E-03 | 1.9844186E-02 | -6.6591493E-03 | 1.2334329E-03 |
| 6 | 0 | -2.4595083E-02 | 8.0551444E-03 | -2.8181858E-03 | 2.417604E-04 |
| 7 | 0 | 5.5409886E-05 | -4.4338835E-05 | -5.657834E-04 | 1.1837942E-05 |
| 8 | 0 | -3.1405149E-02 | 1.4591649E-04 | -2.7462863E-05 | 1.0070785E-05 |
| 9 | 0 | -2.3387984E-02 | -4.8668057E-04 | 9.8341177E-05 | 1.048872E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.05 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The names of the plastics are given without index. 1.530 (cycloolefin) and 1.585 (polycarbonate)
  are used here; with them the focal length is 5.98 mm and the image lies 0.001 mm from the printed
  plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
