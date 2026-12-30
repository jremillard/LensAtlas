# Zoom lens, 10 elements, 36 to 102.003 mm, f/2.6 to 5.83

- lens: US5182673A/embodiment-34
- source: US5182673A
- example: Embodiment 34 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.003
- f_number: 2.6 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 102.003 mm at f/2.6 to 5.83,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 2.6 | 32.05 | 20.328 | 7.132469 |
| 2 | 50.811 | not given | not given | 11.531 | 13.29064 |
| 3 | 102.003 | 5.83 | 11.75 | 0.8 | 34.57729 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.621 | 1.2 | 1.835 / 42.98 | element 1 |
| 2 | 31.535 | 0.917 | air |  |
| 3 | 33.436 | 3.678 | 1.84666 / 23.83 | element 2 |
| 4 | 157.237 | d4 | air |  |
| 5 | 20.207 | 6.041 | 1.60342 / 38.01 | element 3 |
| 6 | -237.2 | 0.1 | air |  |
| 7 | 23.182 | 5.082 | 1.56732 / 42.84 | element 4, asphere |
| 8 | -264.322 | 0.502 | air |  |
| 9 | -77.694 | 0.8 | 1.84666 / 23.83 | element 5 |
| 10 | 16.218 | 4.193 | 1.48749 / 70.44 | element 6 |
| 11 | -56.061 | 1 | air |  |
| 12 | infinity | 11.415 | air | stop |
| 13 | 145.779 | 7.047 | 1.69895 / 30.05 | element 7 |
| 14 | -11.73 | 1 | 1.835 / 42.98 | element 8 |
| 15 | -58.891 | 4.191 | air |  |
| 16 | -13.297 | 1.2 | 1.755 / 52.32 | element 9, asphere |
| 17 | -10497.704 | 3.051 | 1.84666 / 23.83 | element 10 |
| 18 | -61.397 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.67425 | -9.29273E-06 | -3.79749E-08 | -1.7872E-10 | 2.98811E-13 |
| 16 | -0.157338 | 1.46643E-05 | 1.84902E-07 | -1.54313E-09 | 1.04331E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 34 in text.md |
| f_2 | focal length | position 2 | 50.811 | mm | 0.203 | printed | Embodiment 34 in text.md |
| f_3 | focal length | position 3 | 102.003 | mm | 0.408 | printed | Embodiment 34 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d4 of the first position is printed as 26.328. Used here: 20.328, as in embodiment 40
  with the same lens; the printed focal length proves it.
- A of surface 16 is printed as -1.466430E-5. Used here: +1.466430E-5, as in embodiment 40; with
  minus the rays of the edge do not come together at the long end.
- Embodiment 40 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- The table was read by an AI from the text of the patent and traced before it was taken.
