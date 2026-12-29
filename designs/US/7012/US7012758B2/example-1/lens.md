# Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5

- lens: US7012758B2/example-1
- source: US7012758B2
- example: Example 1 (Table 1), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.14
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

- Object at a distance of 701 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.9847 | 2.3 | 1.6031 / 60.70 |  |
| 2 | 23.1831 | 7.181 | air |  |
| 3 | 35.3281 | 1.7 | 1.6584 / 50.90 |  |
| 4 | 19.171 | 5.3787 | air |  |
| 5 | 23.4029 | 2.5 | 1.5305 / 55.72 |  |
| 6 | 11.1985 | 58.0287 | air | asphere |
| 7 | 55.0592 | 1.9967 | 1.7174 / 29.50 |  |
| 8 | -400.164 | 0.21 | air |  |
| 9 | 26.546 | 2.1067 | 1.6200 / 36.30 |  |
| 10 | 72.4371 | 8.8028 | air |  |
| 11 | infinity | 6.4253 | air | stop |
| 12 | -33.1924 | 1 | 1.8061 / 33.30 |  |
| 13 | 16.5257 | 4.1274 | 1.4875 / 70.40 |  |
| 14 | -21.2661 | 8.7953 | air |  |
| 15 | 157.223 | 1 | 1.8061 / 33.30 |  |
| 16 | 19.1645 | 6.7542 | 1.4875 / 70.40 |  |
| 17 | -33.5845 | 0.2 | air |  |
| 18 | 27.1227 | 6.714 | 1.4875 / 70.40 |  |
| 19 | -31.0917 | 2.0083 | air |  |
| 20 | infinity | 21.41 | 1.5168 / 64.20 | prism |
| 21 | infinity | 3.5 | air |  |
| 22 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 23 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.91849 | -1.8745E-05 | -3.11319E-08 | -1.43978E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.039 | printed | text above Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- The calculated focal length is 0.3 % shorter than the printed one, by almost the same amount in
  Examples 1 to 9. The patent traces at the e line but prints the index at the d line; that explains
  only a part of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
