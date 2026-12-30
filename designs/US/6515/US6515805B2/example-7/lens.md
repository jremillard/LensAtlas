# Zoom lens, 3 elements, 1.1 to 3.3 mm, f/2.29 to 4.1

- lens: US6515805B2/example-7
- source: US6515805B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.1 to 3.3
- f_number: 2.29 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 3 elements and 4
aspheric surfaces. The focal length is 1.1 to 3.3 mm at f/2.29 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 1.1 | 2.29 | 5.776 | 0.6 | 0.2992137 |
| 2 | 2.3 | 3.25 | 1.965 | 1.347 | 0.2990578 |
| 3 | 3.3 | 4.1 | 0.8 | 2.005 | 0.2985473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5 | 0.8 | 1.522 / 52.2 | element 1, asphere |
| 2 | 3.209 | d2 | air | asphere |
| 3 | 1.371 | 2.524 | 1.522 / 52.2 | element 2, asphere |
| 4 | -5.023 | 0.2 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | infinity | 0.8 | 1.5168 / 64.2 | element 3 |
| 7 | infinity | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.6532E-02 | -5.0406E-03 | 3.7256E-04 | -6.0834E-06 |
| 2 | 0 | 2.4195E-02 | -6.2748E-03 | -1.1447E-03 | 2.6741E-04 |
| 3 | 0 | -2.8621E-02 | -3.4253E-02 | 3.0036E-02 | -1.9887E-02 |
| 4 | 0 | 2.5671E-01 | -3.0528E+00 | 2.2536E+01 | -5.9558E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.1 | mm | 0.0044 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 2.3 | mm | 0.0092 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 3.3 | mm | 0.0132 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 1.1343), `f_2`
  (calculated 2.2682), `f_3` (calculated 3.2665). The printed focal lengths are rounded to two
  digits.
- A8 of surface 2 is printed as +0.0011447 and was read as negative: only then do rays over the full
  aperture and field meet, at the wide-angle end.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
