# Zoom lens of three lenses for a simple film camera, f = 28.56 to 54.88 mm

- lens: US6525886B1/example-3
- source: US6525886B1
- example: Example 3, FIGS. 2A to 2C
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.56 to 54.88
- f_number: 8 to 11
- half_field_deg: 21.87 to 37.77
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
| 1 | 28.56 | 8 | 3.63 | 10.191 | 9.256 |
| 2 | 41.72 | 9.5 | 4.48 | 6.16 | 23.256 |
| 3 | 54.88 | 11 | 5.09 | 4.063 | 37.251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.5886856724 | 3.32 | 1.595 / 30.9 | asphere |
| 2 | -79.9053920159 | 6.903 | air | asphere |
| 3 | infinity | 1.97 | air | stop |
| 4 | 31.922 | 8.5 | 1.5183 / 64.1 |  |
| 5 | -12.7685 | A | air |  |
| 6 | -10.2526 | 2.12 | 1.5345 / 48.9 |  |
| 7 | -423.736 | back focus | air |  |
| 8 | -280 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.089281E-05 | 7.189489E-07 | -1.899357E-09 | -1.72253E-11 |
| 2 | 0 | 1.499608E-05 | 8.161403E-07 | 6.170526E-09 | -1.572474E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.56 | mm | 0.114 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 41.72 | mm | 0.167 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 54.88 | mm | 0.22 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 9.256 | mm | 0.037 | printed | zoom table |
| bf_2 | back focal length | position 2 | 23.256 | mm | 0.093 | printed | zoom table |
| bf_3 | back focal length | position 3 | 37.251 | mm | 0.149 | printed | zoom table |
| lens_2_f | focal length of the second lens |  | 18.82 | mm | 0.0753 | printed | text |
| lens_3_f | focal length of the third lens |  | -19.7 | mm | 0.0788 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.590, 1.516 (1.517) and 1.532 are those of the d line. The patent weighs the
  colors around 546 nm, and its focal lengths follow only with the indexes of the e line: 1.595,
  1.5183 (1.5187) and 1.5345, calculated from the printed index and Abbe number. With the printed
  indexes all focal lengths would be 0.4 to 0.7 percent too long.
- The best focus with the stop open is up to 0.8 mm in front of or behind the back focus, see "best
  focus" in the patent: -0.151, -0.378, 0.05 mm at the three positions.
- The image surface is a hollow with a radius of 280: the film is bent in the camera.
- The focal length of the front group is printed as 19.523. The table gives 18.521, so 18.523 is
  meant.
- The half field is printed as 37.77 degrees at position 1 and 21.87 degrees at position 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
