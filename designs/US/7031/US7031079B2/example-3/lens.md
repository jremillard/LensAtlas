# Camera lens, 3 elements, 4.212 mm, f/4

- lens: US7031079B2/example-3
- source: US7031079B2
- example: Example 3, table 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Konica Minolta for phones, from the patent "Taking lens system". Three
aspheric lenses with a filter behind them; the stop stands between the first and the second. The
shapes are chosen so that the picture stays sharp when the plastic gets warm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.823 | 1.195 | 1.48749 / 70.44 | element 1, asphere |
| 2 | 17.003 | 0.3 | air | asphere |
| 3 | infinity | 0.575 | air | stop |
| 4 | -1.231 | 1.371 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.881 | 0.1 | air | asphere |
| 6 | 4.98 | 0.749 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.193 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.625943 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.58856 | 8.5264E-03 | 6.1779E-03 | -1.8563E-03 | -1.2302E-03 |
| 2 | 15 | -9.4292E-03 | -3.9468E-02 | 4.3553E-02 | -1.937E-02 |
| 4 | 0.9571 | -2.236E-02 | -2.389E-01 | 2.9336E-01 | 3.6819E-01 |
| 5 | -0.933821 | 5.9525E-02 | -7.0445E-02 | 1.5571E-02 | 5.4156E-03 |
| 6 | 0.2482 | -1.4933E-01 | 5.6598E-02 | -7.6101E-03 | -2.4802E-05 |
| 7 | -7 | -7.4292E-02 | 6.4193E-03 | 1.5186E-03 | -2.9432E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The constant epsilon of the aspheric faces is 1 for a sphere. The conic constant here is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.
