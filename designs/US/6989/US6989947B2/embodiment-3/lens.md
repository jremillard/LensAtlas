# Camera lens, 3 elements, 1 mm, f/3.4

- lens: US6989947B2/embodiment-3
- source: US6989947B2
- example: Embodiment 3, table 3 in text.md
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
| 1 | 0.353 | 0.299 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.611 | 0.0263 | air | asphere |
| 3 | infinity | 0.0646 | air | stop |
| 4 | -0.302 | 0.278 | 1.525 / 56.2 | element 2, asphere |
| 5 | -0.268 | 0.0421 | air | asphere |
| 6 | 2.763 | 0.2106 | 1.525 / 56.2 | element 3, asphere |
| 7 | 1.127 | 0.2703 | air | asphere |
| 8 | infinity | 0.125 | 1.5 | filter |
| 9 | infinity | 0.1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.434 | -4.87E-01 | 9.42E+00 | -5.66E+01 | 1.02E+03 |
| 2 | 9.98 | 2.56E+00 | -4.19E+01 | 3.799E+03 | 2.342E+05 |
| 4 | 0.398 | 5.362E+00 | -7.21E+02 | 8.29E+04 | -2.47E+06 |
| 5 | -0.2502 | 7.99E+00 | 1.319E+01 | 6.734E+01 | 2.543E+03 |
| 6 | 26.64 | -4.317E-03 | 2.109E+00 | 1.19E+01 | -4.1E+01 |
| 7 | -63.1 | -4.17E+00 | 1.755E+01 | -4.46E+01 | 1.401E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.006 | printed | Embodiment 3, table 3 in text.md |
| f_L1 | focal length of lens 1 |  | 1.14 | mm | 0.005 | printed | description of embodiment 3 in text.md |
| f_L2 | focal length of lens 2 |  | 1.19 | mm | 0.005 | printed | description of embodiment 3 in text.md |
| f_L3 | focal length of lens 3 |  | -3.79 | mm | 0.0152 | printed | description of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 0.55 mm is told in the description of the curves.
- The table is scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
