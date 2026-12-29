# Wide-angle projection lens for a mirror chip, 10.25 mm, F/2.5

- lens: US7012758B2/example-10
- source: US7012758B2
- example: Example 10 (Table 28), in text.md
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
- Half field: 46.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.9632 | 5 | 1.5891 / 61.25 |  |
| 2 | 43.0787 | 10.428 | air |  |
| 3 | 92.6295 | 4 | 1.5305 / 55.72 | asphere |
| 4 | 35.1836 | 19.2246 | air | asphere |
| 5 | -183.499 | 2.9 | 1.5891 / 61.25 |  |
| 6 | 44.329 | 87.9838 | air |  |
| 7 | 112.553 | 4.3393 | 1.8061 / 40.72 |  |
| 8 | -296.179 | 44.1009 | air |  |
| 9 | 42.8818 | 1.6839 | 1.7283 / 28.32 |  |
| 10 | 79.9744 | 7.8006 | air |  |
| 11 | infinity | 7.817 | air | stop |
| 12 | -44.9703 | 1.4916 | 1.8061 / 33.27 |  |
| 13 | 49.1158 | 3.2334 | 1.4875 / 70.44 |  |
| 14 | -40.7475 | 18.0791 | air |  |
| 15 | 8009.62 | 1.7962 | 1.8061 / 33.27 |  |
| 16 | 46.7178 | 6.65 | 1.4875 / 70.44 |  |
| 17 | -54.6184 | 0.3 | air |  |
| 18 | 103.512 | 3.7037 | 1.4875 / 70.44 |  |
| 19 | -119.308 | 0.2 | air |  |
| 20 | 48.8057 | 5.8737 | 1.4875 / 70.44 |  |
| 21 | -111.829 | 7.1 | air |  |
| 22 | infinity | 38 | 1.6074 / 56.71 | prism |
| 23 | infinity | 3 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.27499 | 2.79341E-06 | -5.17548E-10 | -1.17149E-13 | 3.94267E-16 | -8.07877E-20 |
| 4 | -1.310755 | 2.54059E-06 | -1.42874E-10 | -1.53145E-12 | 1.60736E-15 | -8.56735E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.25 | mm | 0.04 | printed | text above Table 28 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
