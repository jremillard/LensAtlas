# Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5

- lens: US7012758B2/example-3
- source: US7012758B2
- example: Example 3 (Table 7), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.27
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a flat rear projection television with a chip of tiny mirrors (DMD), by Konica
Minolta. A thick glass block with a mirror face inside the lens bends the light, so that the box of
the set can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 626 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.1684 | 3.2 | 1.6584 / 50.90 |  |
| 2 | 35.0827 | 11.1511 | air |  |
| 3 | 62.5986 | 2.5 | 1.6969 / 55.50 |  |
| 4 | 28.1171 | 7.141 | air |  |
| 5 | 35.4529 | 3 | 1.5305 / 55.72 |  |
| 6 | 16.4013 | 20 | air | asphere |
| 7 | infinity | 68 | 1.5168 / 64.20 | prism that bends the light |
| 8 | infinity | 5 | air |  |
| 9 | 144.486 | 3.7698 | 1.7859 / 43.90 |  |
| 10 | -127.033 | 10.915 | air |  |
| 11 | 44.023 | 2.273 | 1.8340 / 37.30 |  |
| 12 | 85.0514 | 21.6281 | air |  |
| 13 | infinity | 5.2112 | air | stop |
| 14 | -54.9227 | 1 | 1.8061 / 33.30 |  |
| 15 | 22.8877 | 3.7423 | 1.4875 / 70.40 |  |
| 16 | -37.9554 | 13.3324 | air |  |
| 17 | 124.384 | 1.2 | 1.8061 / 33.30 |  |
| 18 | 40.0839 | 7.2286 | 1.4875 / 70.40 |  |
| 19 | -35.8643 | 0.2 | air |  |
| 20 | 33.4548 | 6.9521 | 1.4970 / 81.20 |  |
| 21 | -83.4014 | 4.833 | air |  |
| 22 | infinity | 24 | 1.5168 / 64.20 | prism |
| 23 | infinity | 3.5 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.86672 | -7.28644E-06 | -4.40925E-09 | -1.05076E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.27 | mm | 0.056 | printed | text above Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- The calculated focal length is 0.4 % shorter than the printed one, by almost the same amount in
  Examples 1 to 9. The patent traces at the e line but prints the index at the d line; that explains
  only a part of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
