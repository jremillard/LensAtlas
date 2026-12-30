# Camera lens, 3 elements, 5.428 mm, f/3.2

- lens: US6985307B2/embodiment-3
- source: US6985307B2
- example: Embodiment 3, table 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.428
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
- Field: image heights up to 3.33.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2 | 1.58 | 1.525 / 56.2 | element 1, asphere |
| 2 | 6.92 | 0.09 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.34 | air |  |
| 5 | -2.02 | 1.47 | 1.525 / 56.2 | element 2, asphere |
| 6 | -2.3 | 0.03 | air | asphere |
| 7 | 4.42 | 1.2 | 1.525 / 56.2 | element 3, asphere |
| 8 | 3.25 | 0.7659 | air | asphere |
| 9 | infinity | 0.5 | 1.52 | cover glass |
| 10 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.6E-03 | 6.3E-04 | 7.8E-04 | 0 |
| 2 | 0 | -1.9E-02 | 9.2E-02 | -1.3E-01 | 0 |
| 5 | 0 | -3.8E-03 | -8.5E-02 | 1E-02 | 0 |
| 6 | 0 | -3.5E-02 | -1.3E-02 | 6.5E-03 | 0 |
| 7 | 0 | -8E-02 | -3.4E-04 | 1.27E-03 | 0 |
| 8 | 0 | -4.3E-02 | 1.7E-03 | -1.1E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.428 | mm | 0.0217 | printed | Embodiment 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.032568 | printed | Embodiment 3, table 3 in text.md |
| f_L1 | focal length of lens 1 |  | 4.82 | mm | 0.0193 | printed | description of embodiment 3 in text.md |
| f_L2 | focal length of lens 2 |  | 39.15 | mm | 0.157 | printed | description of embodiment 3 in text.md |
| f_L3 | focal length of lens 3 |  | -36.15 | mm | 0.145 | printed | description of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 3.33 mm is told in the description of the curves.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table prints no index for the cover glass; the text says 1.52.
- The index of the lenses is that of the resin Zeonex 480R.
- The table was read by an AI from the text of the patent and traced before it was taken.
