# Zoom lens, 6 elements, 5.8 to 27.3 mm, f/2.8 to 4.4

- lens: US7042650B2/example-9
- source: US7042650B2
- example: Example 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 27.3
- f_number: 2.8 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 5
aspheric surfaces. The focal length is 5.8 to 27.3 mm at f/2.8 to 4.4. The table gives 3 positions.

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

| position | focal length | F-number | d2 | d7 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.8 | 24.369 | 7.695 | 1.022 | 2.480113 |
| 2 | 17.4 | 4.34 | 4.409 | 5.806 | 17.033 | 1.580144 |
| 3 | 27.3 | 4.4 | 0.8 | 6.183 | 29.983 | 1.028772 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.07 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 9.494 | d2 | air | asphere |
| 3 | 8.798 | 2.582 | 1.7665 / 49.58 | element 2 |
| 4 | -31.132 | 1 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -21.422 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 17.214 | d7 | air | asphere |
| 8 | 25.22 | 2.306 | 1.78148 / 45.82 | element 4 |
| 9 | -26.647 | d9 | air |  |
| 10 | 11.922 | 0.8 | 1.77945 / 23.2 | element 5 |
| 11 | 5.629 | 0.436 | air |  |
| 12 | 5.762 | 3.569 | 1.5251 / 56.38 | element 6 |
| 13 | 148.618 | 1 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.3078E-04 | 1.6001E-05 | -2.1531E-07 | 9.9631E-10 |
| 2 | 0 | -6.0713E-04 | 9.8174E-06 | 2.5688E-07 | -5.9297E-09 |
| 6 | 0 | -9.1072E-04 | 7.7957E-05 | -6.5057E-06 | 2.9025E-07 |
| 7 | 0 | -4.8772E-04 | 1.0174E-04 | -8.8218E-06 | 3.8477E-07 |
| 13 | 0 | 3.9623E-04 | 3.4623E-05 | -2.9175E-06 | 1.1686E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 17.4 | mm | 0.0696 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 13 has no number in the table. It is taken as 1.000, as in most other
  examples; it only shifts the cover glass. The image then lies 2.48, 1.58 and 1.03 behind the cover
  glass, so the space probably varies during zooming.
- A4 of surface 1 is printed 0.33078E-03 without a minus sign. The light only comes together with
  -0.33078E-03; the other examples also have a negative A4 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
