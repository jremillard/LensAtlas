# Zoom lens, 9 elements, 9.2697 to 26.182 mm, f/1.4

- lens: US4906079A/embodiment-6
- source: US4906079A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2697 to 26.182
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 9.2697 to 26.182 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 9.2697 | 1.4 | 0.6 | 0.517 | 16.556 | 0.2498963 |
| 2 | 15.583 | 1.4 | 9.286 | 1.378 | 7.009 | 0.2497085 |
| 3 | 26.182 | 1.4 | 16.341 | 0.5 | 0.832 | 0.2498207 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.524 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 19.08 | 0.6 | air |  |
| 3 | 20.4803 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 195.5354 | d4 | air |  |
| 5 | 38.0267 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 9.7446 | 3.8 | air |  |
| 7 | -21.0838 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 31.2438 | d8 | air |  |
| 9 | 22.4284 | 2.3 | 1.84666 / 23.78 | element 5 |
| 10 | -844.1494 | d10 | air |  |
| 11 | infinity | 1.9626 | air | stop |
| 12 | 23.9559 | 7.3226 | 1.834 / 37.16 | element 6 |
| 13 | -28.1229 | 1.1 | air |  |
| 14 | -11.9093 | 2.1541 | 1.84666 / 23.78 | element 7 |
| 15 | 30.7128 | 0.85 | air |  |
| 16 | -449.3856 | 5.4 | 1.6968 / 55.52 | element 8, asphere |
| 17 | -12.9747 | 0.15 | air |  |
| 18 | 34.1383 | 4.2 | 1.6968 / 55.52 | element 9, asphere |
| 19 | -25.0257 | 1 | air |  |
| 20 | infinity | 12 | 1.51633 / 64.15 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 6 | 1.54771 / 62.83 |  |
| 23 | infinity | 2.5 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -5.1E-05 | -1.5072E-07 | 1.2371E-09 | 1.991E-10 |
| 18 | 0 | 4.9152E-06 | 3.353E-08 | 2.3344E-09 | -2.8938E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.182 | mm | 0.105 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
