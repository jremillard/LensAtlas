# Zoom lens, 9 elements, 36.5 to 115 mm

- lens: US4828372A/embodiment-9
- source: US4828372A
- example: Illustrative Embodiment 9 (Table 17) in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.5 to 115
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.5 to 115 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36.5 | 43.5 | 2.5 | 14.62 | 0.7 | 25.28958 |
| 2 | 50 | 26.75 | 6.75 | 10.37 | 9.63 | 25.29986 |
| 3 | 85 | 8.12 | 11 | 6.12 | 32.84 | 25.24262 |
| 4 | 115 | 1 | 16.25 | 0.87 | 53.37 | 25.21391 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.11 | 2 | 1.8042 / 46.3 | element 1 |
| 2 | 24.06 | 9.2 | air |  |
| 3 | -95.68 | 1.8 | 1.7725 / 49.4 | element 2 |
| 4 | -898.6 | 0.1 | air |  |
| 5 | 37.42 | 3.2 | 1.84666 / 23.6 | element 3 |
| 6 | 65.35 | d6 | air |  |
| 7 | 64.31 | 3.7 | 1.65844 / 50.6 | element 4 |
| 8 | -66.87 | 0.1 | air |  |
| 9 | 18.87 | 7.18 | 1.51742 / 51.9 | element 5 |
| 10 | -81.11 | 1 | 1.84666 / 23.6 | element 6 |
| 11 | 33.99 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -198.8 | 2.7 | 1.69895 / 29.8 | element 7 |
| 14 | -23.75 | 3.34 | air |  |
| 15 | -14.89 | 1.2 | 1.835 / 42.8 | element 8 |
| 16 | -46.49 | d16 | air |  |
| 17 | -53.59 | 3 | 1.64 / 59.9 | element 9 |
| 18 | -40.6 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Illustrative Embodiment 9 (Table 17) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 9 (Table 17) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 9 (Table 17) in text.md |
| f_4 | focal length | position 4 | 115 | mm | 0.46 | printed | Illustrative Embodiment 9 (Table 17) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop moves; its two distances to the neighboring surfaces (d11 and d12) are printed. Their sum
  is 17.12 mm at all positions, the lens table prints 16.25 mm; the focal lengths follow with 17.12.
- f_4 is printed as 115 and calculated as 116.0 mm; the other three agree to 0.1 percent.
- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 24.99 mm. The calculated image lies 25.21 to 25.30 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
