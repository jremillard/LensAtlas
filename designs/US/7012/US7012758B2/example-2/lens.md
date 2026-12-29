# Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5

- lens: US7012758B2/example-2
- source: US7012758B2
- example: Example 2 (Table 4), in text.md
- type: projection lens
- elements: 11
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
Minolta. A long empty space for a mirror inside the lens bends the light, so that the box of the set
can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 509 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.4266 | 4.3 | 1.6204 / 60.30 |  |
| 2 | 38.3472 | 14.6969 | air |  |
| 3 | 79.3991 | 3.3 | 1.6584 / 50.90 |  |
| 4 | 31.1625 | 6.9024 | air |  |
| 5 | 37.7721 | 3.8 | 1.5305 / 55.72 |  |
| 6 | 17.9192 | 92.0019 | air | asphere |
| 7 | 196.242 | 5.1208 | 1.7433 / 49.20 |  |
| 8 | -141.204 | 21.799 | air |  |
| 9 | 39.2986 | 4.9293 | 1.5814 / 40.90 |  |
| 10 | 247.087 | 19.1733 | air |  |
| 11 | infinity | 1.7269 | air | stop |
| 12 | -41.4259 | 2.4999 | 1.8061 / 33.30 |  |
| 13 | 38.6209 | 0.3322 | air |  |
| 14 | 61.0028 | 3.8431 | 1.4875 / 70.40 |  |
| 15 | -27.194 | 17.0348 | air |  |
| 16 | 169.499 | 3.2805 | 1.8061 / 33.30 |  |
| 17 | 28.2157 | 8.8764 | 1.4875 / 70.40 |  |
| 18 | -49.9146 | 1.573 | air |  |
| 19 | 37.9685 | 8.9998 | 1.4970 / 81.20 |  |
| 20 | -49.6922 | 4.8 | air |  |
| 21 | infinity | 24 | 1.5168 / 64.20 | prism |
| 22 | infinity | 3.5 | air |  |
| 23 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 24 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.882 | -5.95803E-06 | -3.40314E-09 | -3.55198E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.27 | mm | 0.056 | printed | text above Table 4 |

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
