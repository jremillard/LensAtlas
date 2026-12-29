# Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5

- lens: US7012758B2/example-8
- source: US7012758B2
- example: Example 8 (Table 22), in text.md
- type: projection lens
- elements: 12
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

- Object at a distance of 699 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3104 | 2.3 | 1.6230 / 58.10 |  |
| 2 | 24.959 | 8.1185 | air |  |
| 3 | 40.799 | 1.7 | 1.6584 / 50.90 |  |
| 4 | 19.9337 | 7.0755 | air |  |
| 5 | 26.3703 | 2.5 | 1.5305 / 55.72 |  |
| 6 | 11.9003 | 58.3771 | air | asphere |
| 7 | 96.4767 | 2.0667 | 1.7552 / 27.50 |  |
| 8 | -270.38 | 0.21 | air |  |
| 9 | 29.7091 | 3.4743 | 1.5814 / 40.90 |  |
| 10 | 876.724 | 12.8879 | air |  |
| 11 | infinity | 2.5627 | air | stop |
| 12 | -33.4387 | 1 | 1.8061 / 33.30 |  |
| 13 | 17.9191 | 3.1606 | 1.4875 / 70.40 |  |
| 14 | -24.2685 | 12.5915 | air |  |
| 15 | -134.998 | 1 | 1.8061 / 33.30 |  |
| 16 | 26.1054 | 5.9772 | 1.4875 / 70.40 |  |
| 17 | -26.6334 | 0.2 | air |  |
| 18 | 32.6139 | 4.3393 | 1.4875 / 70.40 |  |
| 19 | -82.5484 | 0.2 | air |  |
| 20 | 78.6429 | 3.433 | 1.4970 / 81.20 |  |
| 21 | -50.6129 | 2.0083 | air |  |
| 22 | infinity | 21.41 | 1.5168 / 64.20 | prism |
| 23 | infinity | 3.5 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.90018 | -1.77889E-05 | -2.93396E-08 | -9.57305E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.039 | printed | text above Table 22 |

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
