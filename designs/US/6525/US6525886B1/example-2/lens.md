# Zoom lens of three lenses for a simple film camera, f = 30 to 60 mm

- lens: US6525886B1/example-2
- source: US6525886B1
- example: Example 2, FIGS. 1A to 1C
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 60
- f_number: 8.0
- half_field_deg: 20.17 to 36.54
- wavelength_um: 0.5461
- reading: AI

## Description

A very simple zoom lens by Kodak for a cheap 35 mm camera: a weak plastic lens with two aspheric
surfaces in front of the stop, a thick positive lens of glass and a negative lens that moves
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
- Image: surface 8, sphere with the radius -280.

| position | focal length | F-number | stop diameter | A | back focus |
|---|---|---|---|---|---|
| 1 | 30 | 8 | 3.82 | 11.229 | 10 |
| 2 | 45 | 8 | 5.76 | 6.628 | 26.09 |
| 3 | 60 | 8 | 7.72 | 4.328 | 42.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 359.4148725874 | 3.32 | 1.595 / 30.9 | asphere |
| 2 | 142.6838838553 | 7.886 | air | asphere |
| 3 | infinity | 1.917 | air | stop |
| 4 | 30.7474 | 8.5 | 1.5187 / 64.2 |  |
| 5 | -13.4631 | A | air |  |
| 6 | -10.6706 | 1.6 | 1.5345 / 48.8 |  |
| 7 | -214.88 | back focus | air |  |
| 8 | -280 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.08203E-05 | 2.536015E-07 | 1.430412E-08 | -4.306787E-10 | 5.213367E-12 | -2.407614E-14 |
| 2 | 0 | 1.989713E-05 | 1.91235E-07 | 5.116069E-08 | -1.918757E-09 | 3.321462E-11 | -2.255516E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 10 | mm | 0.04 | printed | zoom table |
| bf_2 | back focal length | position 2 | 26.09 | mm | 0.104 | printed | zoom table |
| bf_3 | back focal length | position 3 | 42.17 | mm | 0.169 | printed | zoom table |
| lens_2_f | focal length of the second lens |  | 19.319 | mm | 0.0773 | printed | text |
| lens_3_f | focal length of the third lens |  | -21.072 | mm | 0.0843 | printed | text |
| group_1_f | focal length of surfaces 1 to 5 |  | 19.65 | mm | 0.0786 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.590, 1.516 (1.517) and 1.532 are those of the d line. The patent weighs the
  colors around 546 nm, and its focal lengths follow only with the indexes of the e line: 1.595,
  1.5183 (1.5187) and 1.5345, calculated from the printed index and Abbe number. With the printed
  indexes all focal lengths would be 0.4 to 0.7 percent too long.
- The best focus with the stop open is up to 0.8 mm in front of or behind the back focus, see "best
  focus" in the patent: -0.147, -0.78, 0.084 mm at the three positions.
- The image surface is a hollow with a radius of 280: the film is bent in the camera.
- The half field is printed as 36.54 degrees at position 1 and 20.17 degrees at position 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
