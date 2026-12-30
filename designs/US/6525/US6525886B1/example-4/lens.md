# Zoom lens of three lenses for a simple film camera, f = 35.7 to 68.6 mm

- lens: US6525886B1/example-4
- source: US6525886B1
- example: Example 4, FIGS. 2A to 2C
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.6
- f_number: 8 to 11
- half_field_deg: 17.76 to 31.9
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
| 1 | 35.7 | 8 | 4.52 | 13.384 | 12.45 |
| 2 | 52.15 | 9 | 5.89 | 8.023 | 30.65 |
| 3 | 68.6 | 11 | 6.34 | 5.234 | 48.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.5754345615 | 3.32 | 1.595 / 30.9 | asphere |
| 2 | -111.0691516538 | 7.95 | air | asphere |
| 3 | infinity | 3.728 | air | stop |
| 4 | 46.1515 | 8.261 | 1.5183 / 64.1 |  |
| 5 | -15.7064 | A | air |  |
| 6 | -12.9723 | 1.618 | 1.5345 / 48.9 |  |
| 7 | -216.148 | back focus | air |  |
| 8 | -280 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.12562E-05 | 4.122822E-07 | 5.597426E-09 | -1.732179E-10 | 2.185771E-12 | -1.314E-14 |
| 2 | 0 | 4.282486E-06 | 5.55882E-07 | 4.125799E-09 | 1.755683E-10 | -7.224068E-12 | 4.904076E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 52.15 | mm | 0.209 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 12.45 | mm | 0.0498 | printed | zoom table |
| bf_2 | back focal length | position 2 | 30.65 | mm | 0.123 | printed | zoom table |
| bf_3 | back focal length | position 3 | 48.83 | mm | 0.195 | printed | zoom table |
| lens_2_f | focal length of the second lens |  | 23.692 | mm | 0.0948 | printed | text |
| lens_3_f | focal length of the third lens |  | -25.901 | mm | 0.104 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.590, 1.516 (1.517) and 1.532 are those of the d line. The patent weighs the
  colors around 546 nm, and its focal lengths follow only with the indexes of the e line: 1.595,
  1.5183 (1.5187) and 1.5345, calculated from the printed index and Abbe number. With the printed
  indexes all focal lengths would be 0.4 to 0.7 percent too long.
- The best focus with the stop open is up to 0.8 mm in front of or behind the back focus, see "best
  focus" in the patent: -0.184, -0.584, 0.059 mm at the three positions.
- The image surface is a hollow with a radius of 280: the film is bent in the camera.
- In the text the term H of surface 2 is printed as "-7.224068e-0112". -7.224068e-012 is taken.
- The half field is printed as 31.9 degrees at position 1 and 17.76 degrees at position 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
