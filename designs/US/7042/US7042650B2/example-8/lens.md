# Zoom lens, 6 elements, 5.4 to 20.6 mm, f/2.95 to 5.17

- lens: US7042650B2/example-8
- source: US7042650B2
- example: Example 8 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 20.6
- f_number: 2.95 to 5.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 6
aspheric surfaces. The focal length is 5.4 to 20.6 mm at f/2.95 to 5.17. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.95 | 27.659 | 1.203 | 1 | 0.9945384 |
| 2 | 10.8 | 3.77 | 10.472 | 1.124 | 7.377 | 0.9955379 |
| 3 | 20.6 | 5.17 | 2.342 | 1.059 | 18.676 | 0.9946585 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.963 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 7.832 | d2 | air | asphere |
| 3 | 8.778 | 2.602 | 1.7545 / 51.57 | element 2 |
| 4 | -28.962 | d4 | air |  |
| 5 | -57.008 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 17.293 | 0.959 | air | asphere |
| 7 | infinity | 8.277 | air | stop |
| 8 | 18.935 | 1.734 | 1.7545 / 51.57 | element 4 |
| 9 | -62.011 | d9 | air |  |
| 10 | 311.066 | 0.8 | 1.7985 / 22.6 | element 5 |
| 11 | 9.528 | 0.285 | air |  |
| 12 | 6.284 | 2.98 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -722.778 | 1 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.9643E-04 | 2.0229E-05 | -2.3184E-07 | 8.4402E-10 |
| 2 | 0 | -1.0131E-03 | 9.6708E-06 | 5.1386E-07 | -1.1445E-08 |
| 5 | 0 | -6.2295E-04 | 4.2687E-05 | -3.7154E-06 | 1.864E-07 |
| 6 | 0 | -2.5588E-04 | 5.976E-05 | -5.2924E-06 | 2.7944E-07 |
| 12 | 0 | 7.0969E-04 | -2.6918E-04 | 2.5775E-05 | -1.0884E-06 |
| 13 | 0 | 3.1398E-03 | -4.1392E-04 | 3.3785E-05 | -1.3132E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.0216 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 10.8 | mm | 0.0432 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 20.6 | mm | 0.0824 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The printed focal lengths are rounded to 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
