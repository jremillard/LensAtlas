# Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5

- lens: US7012758B2/example-5
- source: US7012758B2
- example: Example 5 (Table 13), in text.md
- type: projection lens
- elements: 12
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
Minolta. A thick glass block with a mirror face inside the lens bends the light, so that the box of
the set can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 595 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8151 | 3.2 | 1.6031 / 60.70 |  |
| 2 | 35.923 | 11.6172 | air |  |
| 3 | 62.2452 | 2.5 | 1.7130 / 53.90 |  |
| 4 | 28.6619 | 7.4286 | air |  |
| 5 | 35.7256 | 3 | 1.5305 / 55.72 | asphere |
| 6 | 16.4987 | 20 | air | asphere |
| 7 | infinity | 67 | 1.5168 / 64.20 | prism that bends the light |
| 8 | infinity | 5 | air |  |
| 9 | 152.223 | 3.5685 | 1.7859 / 43.90 |  |
| 10 | -148.434 | 5.0892 | air |  |
| 11 | 43.4957 | 2.714 | 1.8340 / 37.30 |  |
| 12 | 87.8835 | 24.1614 | air |  |
| 13 | infinity | 5.1249 | air | stop |
| 14 | -50.7238 | 1 | 1.8061 / 33.30 |  |
| 15 | 23.5256 | 3.5205 | 1.4875 / 70.40 |  |
| 16 | -34.5179 | 14.5594 | air |  |
| 17 | 114.84 | 1.2 | 1.8061 / 33.30 |  |
| 18 | 41.7463 | 7.3874 | 1.4875 / 70.40 |  |
| 19 | -35.8314 | 0.2 | air |  |
| 20 | 32.1309 | 6.7326 | 1.4970 / 81.20 |  |
| 21 | -112.874 | 4.8359 | air |  |
| 22 | infinity | 24 | 1.5168 / 64.20 | prism |
| 23 | infinity | 3.5 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.24443E-06 | -1.1822E-09 | -3.67403E-12 | 4.80843E-15 |
| 6 | -0.87734 | -5.43743E-06 | -8.54385E-09 | -1.04337E-11 | 8.11728E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.44 | mm | 0.057 | printed | text above Table 13 |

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
