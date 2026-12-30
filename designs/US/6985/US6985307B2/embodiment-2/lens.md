# Camera lens, 3 elements, 3.697 mm, f/3.2

- lens: US6985307B2/embodiment-2
- source: US6985307B2
- example: Embodiment 2, table 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.697
- f_number: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Imaging lens". Three
plastic lenses with six aspheric faces. The first is bent around the stop behind it, the second is
bent the other way, and the third corrects the edge of the picture.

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
- Field: image heights up to 2.24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.36 | 1.07 | 1.525 / 56.2 | element 1, asphere |
| 2 | 4.68 | 0.06 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.21 | air |  |
| 5 | -1.37 | 0.95 | 1.525 / 56.2 | element 2, asphere |
| 6 | -1.56 | 0.02 | air | asphere |
| 7 | 3 | 0.81 | 1.525 / 56.2 | element 3, asphere |
| 8 | 2.2 | 0.6238 | air | asphere |
| 9 | infinity | 0.5 | 1.52 | cover glass |
| 10 | infinity | 0.5 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.3E-02 | -1.5E-02 | 3.3E-02 | 0 |
| 2 | 0 | -2.4E-02 | 7.2E-01 | -2.1E+00 | 0 |
| 5 | 0 | 3.3E-02 | -8.3E-01 | 1.9E+00 | 0 |
| 6 | 0 | -1.6E-01 | -1.1E-01 | 1.6E-01 | 0 |
| 7 | 0 | -3.1E-01 | -4.2E-04 | 8.9E-03 | 0 |
| 8 | 0 | -1.48E-01 | 1.21E-02 | -2.8E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.697 | mm | 0.0148 | printed | Embodiment 2, table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.022182 | printed | Embodiment 2, table 2 in text.md |
| f_L1 | focal length of lens 1 |  | 3.29 | mm | 0.0132 | printed | description of embodiment 2 in text.md |
| f_L2 | focal length of lens 2 |  | 29.7 | mm | 0.119 | printed | description of embodiment 2 in text.md |
| f_L3 | focal length of lens 3 |  | -24.12 | mm | 0.0965 | printed | description of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 2.24 mm is told in the description of the curves.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table prints no index for the cover glass; the text says 1.52.
- The index of the lenses is that of the resin Zeonex 480R.
- The table was read by an AI from the text of the patent and traced before it was taken.
