# Zoom lens, 13 elements, 80 to 195.2 mm

- lens: US5579171A/embodiment-2
- source: US5579171A
- example: Table 3, Second Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 195.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens equipped with the image stabilizing
function". It has 13 elements with spherical surfaces only. The focal length is 80 to 195.2 mm. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|
| 1 | 80 | 3.034 | 30.9642 | 17.2245 | 41.3804 |
| 2 | 195.2 | 43.1505 | 1.3584 | 6.7138 | 41.3807 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.097 | 1.7 | 1.80518 / 25.35 | element 1 |
| 2 | 62.65 | 8.1 | 1.62041 / 60.35 | element 2 |
| 3 | -716 | 0.1 | air |  |
| 4 | 132.855 | 4 | 1.51009 / 63.37 | element 3 |
| 5 | 607.3523 | d5 | air |  |
| 6 | -300 | 1 | 1.78797 / 47.47 | element 4 |
| 7 | 53 | 6.1 | 1.7552 / 27.61 | element 5 |
| 8 | -40 | 0.9 | 1.58144 | element 6 |
| 9 | 56.331 | 4.1 | air |  |
| 10 | -44.35 | 1.1 | 1.58913 / 61.09 | element 7 |
| 11 | 179.1653 | d11 | air |  |
| 12 | 155 | 5.5 | 1.62041 / 60.35 | element 8 |
| 13 | -31.792 | 0.9 | 1.7552 / 27.61 | element 9 |
| 14 | -68.9169 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 41.667 | 5.3 | 1.67025 / 57.53 | element 10 |
| 17 | 217.9 | 2 | air |  |
| 18 | -692.473 | 2 | 1.79504 / 28.56 | element 11 |
| 19 | 299.735 | 18.5 | air |  |
| 20 | infinity | 34.9 | air |  |
| 21 | -23.344 | 2.4 | 1.80218 / 44.69 | element 12 |
| 22 | -36.158 | 0.2 | air |  |
| 23 | 72 | 5.3 | 1.58267 / 46.42 | element 13 |
| 24 | -331.3933 | d24 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | Table 3, Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.3804 | mm | 0.48 | printed | Table 3, Second Embodiment in text.md |
| f_2 | focal length | position 2 | 195.2 | mm | 0.781 | printed | Table 3, Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.3807 | mm | 1.1712 | printed | Table 3, Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness of the lens behind surface 8 is printed 4.1000, the same as in
  the next line, and taken as 0.9000. With it both focal lengths and both image distances are as
  printed.
- The patent prints no Abbe number for the glass behind surface 8 (index 1.58144).
- Stop: the text says that the aperture stop S1 lies on the object side of the fourth lens group
  (surface 15) and a fixed stop FS1 behind it (surface 20).
- The third lens group (surfaces 12 to 14) moves sideways to steady the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
