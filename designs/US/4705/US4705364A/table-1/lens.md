# Camera lens, 9 elements, 100 mm, f/2.8

- lens: US4705364A/table-1
- source: US4705364A
- example: TABLE 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Wide angle lens". It has 9 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 527.63 | 24.992 | 1.5168 / 64.1 | element 1 |
| 2 | 105.192 | 49.984 | air |  |
| 3 | 201.287 | 9.997 | 1.77279 / 49.4 | element 2 |
| 4 | 91.11 | 55.483 | air |  |
| 5 | 114.449 | 24.992 | 1.67003 / 47.1 | element 3 |
| 6 | -737.24 | 13.496 | air |  |
| 7 | 326.483 | 47.485 | 1.6935 / 53.8 | element 4 |
| 8 | -92.026 | 23.993 | 1.7552 / 27.6 | element 5 |
| 9 | -207.78 | 4.998 | air |  |
| 10 | infinity | 14.995 | air | stop |
| 11 | -60.235 | 4.998 | 1.7847 / 26.1 | element 6 |
| 12 | -139.846 | 25.992 | 1.6968 / 55.6 | element 7 |
| 13 | -70.366 | 2.499 | air |  |
| 14 | 2086.164 | 18.994 | 1.79668 / 45.5 | element 8 |
| 15 | -128.995 | 8.997 | air |  |
| 16 | -72.981 | 9.997 | 1.58144 / 40.8 | element 9 |
| 17 | -215.418 | 103.904 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 103.904 | mm | 0.6 | printed | TABLE 1 in text.md |
| f_front | focal length of surfaces 1 to 4 |  | -107.76 | mm | 0.003 | printed | phi_12 of TABLE 1 in text.md |
| f_L2 | focal length of surfaces 3 and 4 |  | -224.22 | mm | 0.004 | printed | phi_2 of TABLE 1 in text.md |
| f_L3 | focal length of surfaces 5 to 9 |  | 102.4 | mm | 0.002 | printed | f_3 of TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as 187.432 in the description and in the claim. It cannot be
  right: the focal length is then 113.4 instead of 100, and the power of the first two lenses
  together does not fit. The value 527.63 is calculated. With this one number the focal length
  (99.996), the image distance (103.915, printed 103.904) and the power of the first two lenses
  (-0.00928, printed -0.00928) all fit. In both embodiments the printed radius is about 2.8 times
  too small.
- The stop is a row of its own here, so the later surfaces count one higher than in the patent.
- For an object imaged at -0.1 the patent moves the whole lens and reduces the space behind surface
  6 from 13.496 to 11.8 mm, or moves lenses 2 to 6 only and makes the space behind surface 2 37.676
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
