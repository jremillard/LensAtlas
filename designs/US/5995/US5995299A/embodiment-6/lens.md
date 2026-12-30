# Zoom lens, 7 elements, 36.68 to 87.92 mm, f/5.05 to 12.1

- lens: US5995299A/embodiment-6
- source: US5995299A
- example: Sixth embodiment, TABLE 11 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.68 to 87.92
- f_number: 5.05 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 3 aspheric surfaces. The focal length is 36.68 to 87.92 mm at f/5.05 to 12.1. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d9 | d15 |
|---|---|---|---|---|
| 1 | 36.68 | 5.05 | 6.0966 | 10.1195 |
| 2 | 87.92 | 12.1 | 1.5 | 45.69281 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.016 | 2 | 1.48749 / 70.44 | element 1, asphere |
| 2 | -27.215 | 0.13 | air |  |
| 3 | -18.236 | 0.98 | 1.883 / 40.8 | element 2, asphere |
| 4 | 14.501 | 1.61 | air |  |
| 5 | -31.638 | 1.7 | 1.48749 / 70.44 | element 3 |
| 6 | -9.507 | 1.52 | air |  |
| 7 | -171.738 | 1.56 | 1.5927 / 35.45 | element 4 |
| 8 | -14.553 | 0.95 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | -96.901 | 1.95 | 1.68893 / 31.16 | element 5 |
| 11 | -16.784 | 1.9 | air | asphere |
| 12 | -11.082 | 0.78 | 1.883 / 40.8 | element 6 |
| 13 | -52.602 | 2.77 | air |  |
| 14 | -8.775 | 0.8 | 1.883 / 40.8 | element 7 |
| 15 | -16.572 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.91468784 | 2.498859204108E-04 | 2.53620557552E-07 | 1.127943378E-07 | -7.621912839E-09 |
| 3 | 7.98101584 | 1.528856127E-05 | 3.062646493E-06 | 2.382370894E-07 | -2.957051619E-09 |
| 11 | 1.06181303 | -7.613346094E-05 | -1.86410334E-06 | 7.153711129E-09 | -3.230579788E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.68 | mm | 0.147 | printed | Sixth embodiment, TABLE 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.1195 | mm | 0.22008 | printed | Sixth embodiment, TABLE 11 in text.md |
| f_2 | focal length | position 2 | 87.92 | mm | 0.352 | printed | Sixth embodiment, TABLE 11 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 20.41 | mm | 0.163 | printed | TABLE 13 in text.md: f1/fw = 0.5565 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- The terms A4 and A6 of surface 1 are printed with minus signs. Used here with plus signs. With the
  printed signs the light does not come together at all; with plus signs the lens is as sharp as the
  other examples.
- The back focal length at the longest focal length is printed as 30.02 mm, the number of the fifth
  embodiment. The table gives 45.69 mm.
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
