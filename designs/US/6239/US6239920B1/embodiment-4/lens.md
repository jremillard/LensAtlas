# Zoom lens, 9 elements, 4.4 to 12.6 mm, f/2.2

- lens: US6239920B1/embodiment-4
- source: US6239920B1
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 12.6
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 1
aspheric surface. The focal length is 4.4 to 12.6 mm at f/2.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.2 | 0.744 | 9.561 | 5.387 | 3 | 3.611223 |
| 2 | 8.4 | 2.2 | 6.119 | 4.186 | 3.034 | 5.35 | 3.61398 |
| 3 | 12.6 | 2.2 | 8.642 | 1.663 | 1.442 | 6.94 | 3.615978 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36 | 1.1 | 1.81263 / 25.46 | element 1 |
| 2 | 19.396 | 0.72 | air |  |
| 3 | 22.7 | 4.81 | 1.62555 / 58.12 | element 2 |
| 4 | 758.001 | 0.2 | air |  |
| 5 | 20.5 | 3.13 | 1.77621 / 49.62 | element 3 |
| 6 | 74 | d6 | air |  |
| 7 | 37.6 | 0.78 | 1.81081 / 40.73 | element 4 |
| 8 | 4.88 | 2.67 | air |  |
| 9 | -7.26 | 0.77 | 1.6998 / 55.46 | element 5 |
| 10 | 10.25 | 1.95 | 1.85505 / 23.78 | element 6 |
| 11 | -28.79 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 13 | 2.32 | 1.59142 / 61.25 | element 7, asphere |
| 14 | -22.444 | d14 | air |  |
| 15 | 14.86 | 0.78 | 1.85505 / 23.78 | element 8 |
| 16 | 4.9 | 3.8 | 1.66152 / 50.85 | element 9 |
| 17 | -12.89 | d17 | air |  |
| 18 | infinity | 4 | 1.51872 / 64.2 | filter |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.62E-04 | -8.35E-07 | 2.34E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.033 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8.4 | mm | 0.0336 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.0504 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal; the table gives values up to 1.6 % longer, as in
  the other embodiments.
- On the axis the light is spread over about 0.1 mm at f/2.2 with the printed aspheric terms, ten
  times as much as in embodiments 5 and 7 at their smaller apertures. A term may be misprinted; no
  single change makes it sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
