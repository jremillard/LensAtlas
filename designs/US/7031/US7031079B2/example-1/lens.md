# Camera lens, 3 elements, 3.382 mm, f/2.8

- lens: US7031079B2/example-1
- source: US7031079B2
- example: Example 1, table 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.382
- f_number: 2.8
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
| 1 | -10.748 | 0.756 | 1.53048 / 55.72 | element 1, asphere |
| 2 | -6.165 | 0.933 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -12.672 | 1.734 | 1.48749 / 70.44 | element 2, asphere |
| 5 | -0.898 | 0.1 | air | asphere |
| 6 | 5.623 | 0.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.145 | 1.3 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.5357336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -50 | 1.9628E-02 | 4.2261E-03 | -1.4046E-03 | 2.4571E-04 |
| 2 | -7.1499 | 4.63E-02 | 5.8156E-03 | -5.5287E-03 | 2.5143E-03 |
| 4 | -2 | -3.6178E-02 | -3.5359E-02 | 3.3661E-02 | -7.6906E-02 |
| 5 | -2 | 8.8131E-03 | -1.0394E-01 | 6.6365E-02 | -2.1004E-02 |
| 6 | -2.9193 | -5.1842E-02 | 7.5512E-04 | 2.3514E-03 | -2.1619E-03 |
| 7 | -5.5157 | -4.4404E-02 | 1.9663E-02 | -7.3281E-03 | 9.2529E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.382 | mm | 0.0135 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The constant epsilon of the aspheric faces is 1 for a sphere. The conic constant here is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.
