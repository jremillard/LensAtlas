# Camera lens, 3 elements, 6.52 mm, f/3.3

- lens: US6985307B2/embodiment-4
- source: US6985307B2
- example: Embodiment 4, table 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.52
- f_number: 3.3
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
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4 | 1.89 | 1.525 / 56.2 | element 1, asphere |
| 2 | 8.3 | 0.11 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.42 | air |  |
| 5 | -2.43 | 1.76 | 1.525 / 56.2 | element 2, asphere |
| 6 | -2.77 | 0.036 | air | asphere |
| 7 | 5.3 | 1.44 | 1.525 / 56.2 | element 3, asphere |
| 8 | 3.9 | 1.1894 | air | asphere |
| 9 | infinity | 0.5 | 1.52 | cover glass |
| 10 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.7E-03 | 3.9E-05 | 2.4E-04 | 0 |
| 2 | 0 | -1E-02 | 3.4E-02 | -3.8E-02 | 0 |
| 5 | 0 | -2.2E-03 | -4.3E-02 | 1.4E-02 | 0 |
| 6 | 0 | -2.4E-02 | -7.1E-03 | 2.5E-03 | 0 |
| 7 | 0 | -5.6E-02 | 1.1E-03 | 1.2E-04 | 0 |
| 8 | 0 | -2.9E-02 | 1.3E-03 | -8.9E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.52 | mm | 0.0261 | printed | Embodiment 4, table 4 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.03912 | printed | Embodiment 4, table 4 in text.md |
| f_L1 | focal length of lens 1 |  | 5.79 | mm | 0.0232 | printed | description of embodiment 4 in text.md |
| f_L2 | focal length of lens 2 |  | 48.22 | mm | 0.193 | printed | description of embodiment 4 in text.md |
| f_L3 | focal length of lens 3 |  | -43.54 | mm | 0.174 | printed | description of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 4 mm is told in the description of the curves.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table prints no index for the cover glass; the text says 1.52.
- The index of the lenses is that of the resin Zeonex 480R.
- The table was read by an AI from the text of the patent and traced before it was taken.
