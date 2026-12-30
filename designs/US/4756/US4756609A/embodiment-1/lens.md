# Zoom lens, 7 elements, 35.06 to 104.56 mm

- lens: US4756609A/embodiment-1
- source: US4756609A
- example: Embodiment 1 (claim 6) in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35.06 to 104.56
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Four component compact zoom lens". It has 7
elements and 1 aspheric surface. The focal length is 35.06 to 104.56 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d5 | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 35.06 | 7.622 | 8.023 | 8.699 | 8.25 |
| 2 | 50.48 | 5.789 | 7.42 | 4.353 | 21.8 |
| 3 | 72.77 | 3.266 | 6.221 | 1.972 | 39.76 |
| 4 | 104.56 | 1 | 5.109 | 0.5 | 64.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.7439 | 2.5 | 1.71301 / 53.8 | element 1 |
| 2 | -99.0606 | d2 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 39.095105 | 3.8 | 1.804 / 46.6 | element 2, asphere |
| 5 | -50.2153 | d5 | air |  |
| 6 | 46.3678 | 1.5 | 1.84666 / 23.8 | element 3 |
| 7 | 16.5287 | 6.269 | 1.49783 / 67 | element 4 |
| 8 | -23.9031 | d8 | air |  |
| 9 | -50.4295 | 4.58 | 1.84666 / 23.8 | element 5 |
| 10 | -18.7258 | 0.1 | air |  |
| 11 | -22.1134 | 1.8 | 1.79952 / 42.2 | element 6 |
| 12 | -58.766 | 3.588 | air |  |
| 13 | -16.8917 | 2 | 1.691 / 54.7 | element 7 |
| 14 | 146.044 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 12.0445 | -3.7847E-05 | -2.6615E-07 | 2.6087E-09 | -3.3251E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.06 | mm | 0.14 | printed | Embodiment 1 (claim 6) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.25 | mm | 0.6 | printed | Embodiment 1 (claim 6) in text.md |
| f_2 | focal length | position 2 | 50.48 | mm | 0.202 | printed | Embodiment 1 (claim 6) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.8 | mm | 0.6 | printed | Embodiment 1 (claim 6) in text.md |
| f_3 | focal length | position 3 | 72.77 | mm | 0.291 | printed | Embodiment 1 (claim 6) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.76 | mm | 0.6 | printed | Embodiment 1 (claim 6) in text.md |
| f_4 | focal length | position 4 | 104.56 | mm | 0.418 | printed | Embodiment 1 (claim 6) in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 64.2 | mm | 0.6 | printed | Embodiment 1 (claim 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The vertex radius of the aspheric surface 4 is one divided by the printed curvature C.
- The table stands in claim 6; the aspheric terms stand in the description.
- The stop has a clear diameter of 17.20 mm.
- The F-number is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
