# Zoom lens, 8 elements, 36.501 to 102.009 mm, f/2.91 to 5.9

- lens: US5182673A/embodiment-12
- source: US5182673A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.501 to 102.009
- f_number: 2.91 to 5.9
- half_field_deg: 31.65 to 11.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.501 to 102.009 mm at f/2.91 to
5.9, with a half field of 31.65 to 11.25 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36.501 | 2.91 | 31.65 | 30.306 | 8.695978 |
| 2 | 61.004 | not given | not given | 11.851 | 18.35902 |
| 3 | 102.009 | 5.9 | 11.25 | 0.8 | 34.52926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.3 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 30.882 | 0.804 | air |  |
| 3 | 32.072 | 4.692 | 1.76182 / 26.55 | element 2 |
| 4 | 8312.033 | d4 | air |  |
| 5 | 19.371 | 5.138 | 1.51823 / 58.96 | element 3 |
| 6 | -110.256 | 1.657 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 27.31 | 3.557 | 1.51602 / 56.77 | element 4, asphere |
| 9 | -38.223 | 0.8 | 1.84666 / 23.83 | element 5 |
| 10 | 81.35 | 4.431 | air |  |
| 11 | infinity | 12.226 | air |  |
| 12 | 175.268 | 6.711 | 1.69895 / 30.05 | element 6 |
| 13 | -11.845 | 0.8 | 1.883 / 40.8 | element 7 |
| 14 | -93.359 | 6.106 | air |  |
| 15 | -10.865 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 16 | -29.498 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.100163 | -7.71504E-06 | -7.48223E-08 | 2.27715E-10 | -3.21628E-12 |
| 15 | -0.683131 | -2.92199E-05 | 9.16265E-08 | -2.54835E-09 | 8.62893E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.501 | mm | 0.146 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 61.004 | mm | 0.244 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 102.009 | mm | 0.408 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 43 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- Surface 11 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
