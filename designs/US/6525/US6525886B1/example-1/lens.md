# Zoom lens of three lenses for a simple film camera, f = 30.6 to 58.8 mm

- lens: US6525886B1/example-1
- source: US6525886B1
- example: Example 1, FIGS. 1A to 1C
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.6 to 58.8
- f_number: 8 to 11
- half_field_deg: 20.41 to 36.02
- wavelength_um: 0.5461
- reading: AI

## Description

A very simple zoom lens by Kodak for a cheap 35 mm camera: a weak plastic lens with one aspheric
surface in front of the stop, a thick positive lens of glass and a negative lens that moves
separately. The film is curved to help the simple lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), calculated from the printed index and Abbe number at
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.58.
- Image: surface 8, sphere with the radius -327.59.

| position | focal length | F-number | stop diameter | A | back focus |
|---|---|---|---|---|---|
| 1 | 30.6 | 8 | 3.79 | 10.131 | 10.011 |
| 2 | 44.7 | 9.5 | 4.67 | 6.049 | 24.529 |
| 3 | 58.8 | 11 | 5.31 | 3.925 | 39.044 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.4041024247 | 3 | 1.595 / 30.9 | asphere |
| 2 | 94.58052 | 7.95 | air |  |
| 3 | infinity | 2.737 | air | stop |
| 4 | 28.5354 | 8.5 | 1.5183 / 64.1 |  |
| 5 | -13.93 | A | air |  |
| 6 | -10.7888 | 2 | 1.5345 / 48.9 |  |
| 7 | infinity | back focus | air |  |
| 8 | -327.59 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.419951E-05 | 2.790696E-07 | -1.222661E-08 | 2.959716E-10 | -3.535696E-12 | 1.613439E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.6 | mm | 0.122 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 44.7 | mm | 0.179 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 10.011 | mm | 0.04 | printed | zoom table |
| bf_2 | back focal length | position 2 | 24.529 | mm | 0.0981 | printed | zoom table |
| bf_3 | back focal length | position 3 | 39.044 | mm | 0.156 | printed | zoom table |
| lens_2_f | focal length of the second lens |  | 19.386 | mm | 0.0775 | printed | text |
| lens_3_f | focal length of the third lens |  | -20.192 | mm | 0.0808 | printed | text |
| group_1_f | focal length of surfaces 1 to 5 |  | 19.611 | mm | 0.0784 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.590, 1.516 (1.517) and 1.532 are those of the d line. The patent weighs the
  colors around 546 nm, and its focal lengths follow only with the indexes of the e line: 1.595,
  1.5183 (1.5187) and 1.5345, calculated from the printed index and Abbe number. With the printed
  indexes all focal lengths would be 0.4 to 0.7 percent too long.
- The best focus with the stop open is up to 0.8 mm in front of or behind the back focus, see "best
  focus" in the patent: -0.175, -0.4, 0.171 mm at the three positions.
- The image surface is a hollow with a radius of 327.59: the film is bent in the camera.
- The half field is printed as 36.02 degrees at position 1 and 20.41 degrees at position 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
