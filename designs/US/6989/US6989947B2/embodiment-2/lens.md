# Camera lens, 3 elements, 1 mm, f/3.4

- lens: US6989947B2/embodiment-2
- source: US6989947B2
- example: Embodiment 2, table 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Imaging lens". Three
plastic lenses with six aspheric faces. The stop stands behind the first lens. The second is bent
towards it, and the third corrects the edge of the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.55.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.351 | 0.2977 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.608 | 0.0263 | air | asphere |
| 3 | infinity | 0.0643 | air | stop |
| 4 | -0.3 | 0.2768 | 1.525 / 56.2 | element 2, asphere |
| 5 | -0.267 | 0.0266 | air | asphere |
| 6 | 2.751 | 0.2097 | 1.525 / 56.2 | element 3, asphere |
| 7 | 1.122 | 0.2814 | air | asphere |
| 8 | infinity | 0.1328 | 1.5 | filter |
| 9 | infinity | 0.1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.409 | -5.85E-01 | 1.123E+01 | -6.07E+01 | 8.652E+02 |
| 2 | 9.71 | 2.65E+00 | -1.529E+02 | -3.76E+02 | 5.62E+05 |
| 4 | 0.394 | 5.911E+00 | -8.411E+02 | 8.2E+04 | -2.55E+06 |
| 5 | -0.2256 | 9.19E+00 | 2.86E+00 | 1.464E+02 | 3.23E+03 |
| 6 | 25.4 | 9.43E-02 | 2.392E+00 | 1.42E+01 | -5.04E+01 |
| 7 | -79 | -4.337E+00 | 1.82E+01 | -4.13E+01 | 1.392E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2, table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.006 | printed | Embodiment 2, table 2 in text.md |
| f_L1 | focal length of lens 1 |  | 1.13 | mm | 0.005 | printed | description of embodiment 2 in text.md |
| f_L2 | focal length of lens 2 |  | 1.19 | mm | 0.005 | printed | description of embodiment 2 in text.md |
| f_L3 | focal length of lens 3 |  | -3.77 | mm | 0.0151 | printed | description of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 0.55 mm is told in the description of the curves.
- The table is scaled to a focal length of 1 mm.
- The text of this table has lost most decimal points ("r1 = 0351", "d1 = 02977", "N1 = 1525"). They
  were put back as in the tables of the other embodiments; the printed focal length and image
  distance then fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
