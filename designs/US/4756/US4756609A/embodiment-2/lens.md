# Zoom lens, 7 elements, 35.02 to 104.79 mm

- lens: US4756609A/embodiment-2
- source: US4756609A
- example: Embodiment 2 (claim 7) in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35.02 to 104.79
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Four component compact zoom lens". It has 7
elements and 1 aspheric surface. The focal length is 35.02 to 104.79 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d6 | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 35.02 | 7.771 | 4.419 | 6.161 | 7.95 |
| 2 | 50.49 | 7.353 | 3.312 | 2.723 | 21.46 |
| 3 | 72.8 | 4.816 | 2.183 | 1.121 | 38.41 |
| 4 | 104.79 | 1 | 1.563 | 0.5 | 58.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.5947 | 2.5 | 1.57958 / 53.7 | element 1 |
| 2 | -166.152 | d2 | air |  |
| 3 | infinity | 0.2 | air |  |
| 4 | 28.837999 | 4 | 1.53172 / 48.8 | element 2, asphere |
| 5 | -27.494 | 4.6 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 54.4437 | 1.5 | 1.84666 / 23.8 | element 3 |
| 8 | 15.0805 | 5.125 | 1.49783 / 67 | element 4 |
| 9 | -17.0839 | d9 | air |  |
| 10 | -40.7438 | 5.645 | 1.84666 / 23.8 | element 5 |
| 11 | -10.541 | 1.8 | 1.70181 / 41 | element 6 |
| 12 | -150.263 | 3.89 | air |  |
| 13 | -13.9956 | 2 | 1.65016 / 39.2 | element 7 |
| 14 | 1438.91 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.2786E-05 | -1.1867E-07 | 9.8374E-09 | -7.5315E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.02 | mm | 0.14 | printed | Embodiment 2 (claim 7) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.95 | mm | 0.6 | printed | Embodiment 2 (claim 7) in text.md |
| f_2 | focal length | position 2 | 50.49 | mm | 0.202 | printed | Embodiment 2 (claim 7) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.46 | mm | 0.6 | printed | Embodiment 2 (claim 7) in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | Embodiment 2 (claim 7) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.41 | mm | 0.6 | printed | Embodiment 2 (claim 7) in text.md |
| f_4 | focal length | position 4 | 104.79 | mm | 0.419 | printed | Embodiment 2 (claim 7) in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 58.69 | mm | 0.6 | printed | Embodiment 2 (claim 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The vertex radius of the aspheric surface 4 is one divided by the printed curvature C.
- The table stands in claim 7; the aspheric terms stand in the description.
- The thickness t_26 is printed as 3.890, the same number as the next space. With 1.80, the
  thickness of this element in embodiments 1 and 3, all four focal lengths follow to 0.4 percent and
  the last component has its printed focal length -19.38 mm; with 3.890 the focal lengths are 6 to
  15 percent too short. No conic constant is printed; it is taken as 0.
- Surface 3 is a baffle that moves with the second component.
- The F-number is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
