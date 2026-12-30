# Camera lens, 3 elements, 3.656 mm, f/3

- lens: US6985307B2/embodiment-1
- source: US6985307B2
- example: Embodiment 1, table 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.656
- f_number: 3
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
| 1 | 1.34 | 1.05 | 1.525 / 56.2 | element 1, asphere |
| 2 | 4.61 | 0.06 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.21 | air |  |
| 5 | -1.35 | 1 | 1.525 / 56.2 | element 2, asphere |
| 6 | -1.54 | 0.02 | air | asphere |
| 7 | 2.95 | 0.7994 | 1.525 / 56.2 | element 3, asphere |
| 8 | 2.17 | 0.599 | air | asphere |
| 9 | infinity | 0.5 | 1.52 | cover glass |
| 10 | infinity | 0.5 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3E-02 | -2E-02 | 3.6E-02 | 0 |
| 2 | 0 | -2.6E-02 | 6.6E-01 | -2E+00 | 0 |
| 5 | 0 | 1.4E-02 | -1E+00 | 2.65E+00 | 0 |
| 6 | 0 | -1E-01 | -2.3E-01 | 2.3E-01 | 0 |
| 7 | 0 | -2.8E-01 | -5.4E-02 | 3.3E-02 | 0 |
| 8 | 0 | -1.5E-01 | 1E-02 | -3E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.656 | mm | 0.0146 | printed | Embodiment 1, table 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.021936 | printed | Embodiment 1, table 1 in text.md |
| f_L1 | focal length of lens 1 |  | 3.24 | mm | 0.013 | printed | description of embodiment 1 in text.md |
| f_L2 | focal length of lens 2 |  | 25.67 | mm | 0.103 | printed | description of embodiment 1 in text.md |
| f_L3 | focal length of lens 3 |  | -24.15 | mm | 0.0966 | printed | description of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 2.24 mm is told in the description of the curves.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table prints no index for the cover glass; the text says 1.52.
- The index of the lenses is that of the resin Zeonex 480R.
- The table was read by an AI from the text of the patent and traced before it was taken.
