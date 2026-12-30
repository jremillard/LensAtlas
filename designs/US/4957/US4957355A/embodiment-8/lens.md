# Camera lens, 12 elements, 20.399 mm, f/2.85

- lens: US4957355A/embodiment-8
- source: US4957355A
- example: Embodiment 8 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.399
- f_number: 2.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 12 elements and 1
aspheric surface. The focal length is 20.399 mm at f/2.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.65 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.812 | 6.5 | 1.49782 / 82.6 | element 1 |
| 2 | 90.75 | 0.1 | air |  |
| 3 | 26.141 | 1 | 1.79504 / 28.6 | element 2 |
| 4 | 11.2 | 5 | air |  |
| 5 | 24.099 | 1 | 1.67025 / 57.6 | element 3 |
| 6 | 9.688 | 4.5 | air |  |
| 7 | -623.994 | 1 | 1.7481 / 52.3 | element 4 |
| 8 | 14.282 | 8 | 1.6727 / 32.2 | element 5 |
| 9 | -41.455 | 0.1 | air |  |
| 10 | 38.129 | 3.5 | 1.69911 / 27.8 | element 6 |
| 11 | 262.071 | 1.1 | air |  |
| 12 | -27.367 | 3.4 | 1.59507 / 35.5 | element 7 |
| 13 | -16.025 | 2.75 | air |  |
| 14 | -90.562 | 3.75 | 1.78797 / 47.5 | element 8 |
| 15 | -28.133 | 1.2 | 1.7847 / 26.1 | element 9 |
| 16 | 65.224 | 1.05 | air |  |
| 17 | -428.801 | 3.2 | 1.50137 / 56.6 | element 10 |
| 18 | -20.385 | 3.5 | air |  |
| 19 | -150.791 | 5 | 1.62041 / 60.1 | element 11, asphere |
| 20 | -13.658 | 1.6 | 1.73046 / 25.5 | element 12 |
| 21 | -25.895 | 37.896 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -1.09E-05 | 6.489E-09 | -3.739E-10 | 1.233E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.399 | mm | 0.0816 | printed | Embodiment 8 in text.md |
| bf | paraxial focus from the last surface |  | 37.896 | mm | 0.122394 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The text also prints the spaces for the nearest object.
- The text prints k = 1.0 for the asphere. By its equation this is a sphere as the base (conic
  constant 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
