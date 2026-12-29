# Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5

- lens: US7012758B2/example-6
- source: US7012758B2
- example: Example 6 (Table 16), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.44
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

- Object at a distance of 589 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9726 | 3.5 | 1.6230 / 58.10 |  |
| 2 | 40.8718 | 14.4611 | air |  |
| 3 | 81.8907 | 2.6 | 1.6584 / 50.90 |  |
| 4 | 32.2442 | 8.408 | air |  |
| 5 | 41.8584 | 3.5 | 1.5305 / 55.72 |  |
| 6 | 18.4308 | 110 | air | asphere |
| 7 | 124.38 | 4.184 | 1.7859 / 43.90 |  |
| 8 | -200.246 | 6.0929 | air |  |
| 9 | 41.5081 | 3.5495 | 1.7130 / 53.90 |  |
| 10 | 89.2035 | 23.3797 | air |  |
| 11 | infinity | 0.1693 | air | stop |
| 12 | -422.122 | 1 | 1.8061 / 33.30 |  |
| 13 | 26.5122 | 0.4 | air |  |
| 14 | 35.4377 | 2.5143 | 1.4875 / 70.40 |  |
| 15 | -94.2343 | 27.6287 | air |  |
| 16 | 190.474 | 1.2 | 1.8061 / 33.30 |  |
| 17 | 25.9367 | 7.9998 | 1.4875 / 70.40 |  |
| 18 | -50.6901 | 0.2 | air |  |
| 19 | 33.9322 | 8.3744 | 1.4970 / 81.20 |  |
| 20 | -49.3424 | 4.8284 | air |  |
| 21 | infinity | 24 | 1.5168 / 64.20 | prism |
| 22 | infinity | 3.5 | air |  |
| 23 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 24 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.93112 | -4.6266E-06 | -1.14156E-09 | -4.24318E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.44 | mm | 0.057 | printed | text above Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- The calculated focal length is 0.4 % shorter than the printed one, by almost the same amount in
  Examples 1 to 9. The patent traces at the e line but prints the index at the d line; that explains
  only a part of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
