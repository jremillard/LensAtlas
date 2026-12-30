# Camera lens, 12 elements, 20.396 mm, f/2.86

- lens: US4957355A/embodiment-9
- source: US4957355A
- example: Embodiment 9 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.396
- f_number: 2.86
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 12 elements and 1
aspheric surface. The focal length is 20.396 mm at f/2.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.838 | 5.5 | 1.49782 / 82.6 | element 1 |
| 2 | 98.286 | 0.1 | air |  |
| 3 | 20.435 | 1 | 1.79504 / 28.6 | element 2 |
| 4 | 10.557 | 4.5 | air |  |
| 5 | 23.243 | 1 | 1.77279 / 49.4 | element 3 |
| 6 | 9.546 | 3.8 | air |  |
| 7 | 192.347 | 1 | 1.7481 / 52.3 | element 4 |
| 8 | 9.754 | 8 | 1.6727 / 32.2 | element 5 |
| 9 | -54.36 | 0.1 | air |  |
| 10 | 40.298 | 3.5 | 1.69911 / 27.8 | element 6 |
| 11 | 224.269 | 1.1 | air |  |
| 12 | -30.795 | 3.5 | 1.59507 / 35.5 | element 7 |
| 13 | -16.084 | 2.3 | air |  |
| 14 | -86.714 | 3.75 | 1.78797 / 47.5 | element 8 |
| 15 | -18.905 | 1.2 | 1.7847 / 26.1 | element 9 |
| 16 | 63.203 | 0.6 | air |  |
| 17 | -782.958 | 2.5 | 1.50137 / 56.3 | element 10 |
| 18 | -18.19 | 3.5 | air |  |
| 19 | -88.061 | 4 | 1.62041 / 60.1 | element 11, asphere |
| 20 | -16.625 | 1 | air |  |
| 21 | -15.481 | 1.6 | 1.73046 / 25.5 | element 12 |
| 22 | -22.97 | 37.886 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -1.043E-05 | 3.801E-08 | -6.003E-10 | 1.742E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.396 | mm | 0.0816 | printed | Embodiment 9 in text.md |
| bf | paraxial focus from the last surface |  | 37.886 | mm | 0.122376 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The text also prints the spaces for the nearest object.
- The text prints k = 1.0 for the asphere. By its equation this is a sphere as the base (conic
  constant 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
