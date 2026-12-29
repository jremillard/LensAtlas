# Wide-angle projection lens for a mirror chip, 10.25 mm, F/2.5

- lens: US7012758B2/example-12
- source: US7012758B2
- example: Example 12 (Table 34), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.25
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a flat rear projection television with a chip of tiny mirrors (DMD), by Konica
Minolta. A long empty space for a mirror inside the lens bends the light, so that the box of the set
can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 683 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.2207 | 5 | 1.5891 / 61.25 |  |
| 2 | 44.0825 | 8.6751 | air |  |
| 3 | 45.7905 | 4 | 1.4930 / 58.34 | asphere |
| 4 | 24.2511 | 21.3972 | air | asphere |
| 5 | -18743.8 | 2.9 | 1.5891 / 61.25 |  |
| 6 | 39.9613 | 99.8865 | air |  |
| 7 | 95.5649 | 4.535 | 1.7433 / 49.22 |  |
| 8 | -194.505 | 0.2012 | air |  |
| 9 | 56.7573 | 2 | 1.7552 / 27.53 |  |
| 10 | 71.0455 | 34.2892 | air |  |
| 11 | infinity | 6.9464 | air | stop |
| 12 | 208.69 | 3.0021 | 1.5891 / 61.25 |  |
| 13 | -21.4703 | 1.0286 | 1.8061 / 40.72 |  |
| 14 | 121.913 | 14.048 | air |  |
| 15 | -177.461 | 1.8 | 1.8061 / 33.27 |  |
| 16 | 38.73 | 7.5015 | 1.4875 / 70.44 |  |
| 17 | -40.0741 | 0.2 | air |  |
| 18 | 161.255 | 3.7751 | 1.4875 / 70.44 |  |
| 19 | -76.2565 | 0.2 | air |  |
| 20 | 48.1513 | 7.5779 | 1.4875 / 70.44 |  |
| 21 | -56.052 | 7.1 | air |  |
| 22 | infinity | 38 | 1.6074 / 56.71 | prism |
| 23 | infinity | 3 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -9.11349 | 3.53494E-06 | -1.22211E-09 | 1.0867E-12 | -3.38402E-16 |
| 4 | -2.075 | 1.9695E-06 | 1.14573E-09 | -4.05748E-13 | -7.58541E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.25 | mm | 0.04 | printed | text above Table 34 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
