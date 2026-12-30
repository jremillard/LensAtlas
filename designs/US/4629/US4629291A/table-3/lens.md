# Zoom lens, 14 elements, 28.8 to 131 mm, f/3.35 to 4.58

- lens: US4629291A/table-3
- source: US4629291A
- example: TABLE III in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 131
- f_number: 3.35 to 4.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 28.8 to 131 mm at f/3.35 to 4.58. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d13 | d18 | d27 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.35 | 0.59 | 22.505 | 14.738 | 50.838 |
| 2 | 50 | 3.8 | 14.896 | 13.453 | 9.485 | 61.441 |
| 3 | 85 | 4.3 | 26.611 | 6.794 | 4.428 | 71.438 |
| 4 | 131 | 4.58 | 35.526 | 1.4 | 0.908 | 76.395 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.991 | 2.457 | 1.805 / 25.5 | element 1 |
| 2 | 54.142 | 0.5 | air |  |
| 3 | 52.81 | 8.745 | 1.487 / 70.4 | element 2 |
| 4 | -235.507 | 0.098 | air |  |
| 5 | 46.387 | 3.994 | 1.669 / 44.9 | element 3 |
| 6 | 109.182 | d6 | air |  |
| 7 | 78.065 | 1.572 | 1.834 / 37.3 | element 4 |
| 8 | 17.446 | 5.632 | air |  |
| 9 | -63.185 | 2.6 | 1.487 / 70.4 | element 5 |
| 10 | -27.228 | 0.6 | air |  |
| 11 | -24.362 | 1.179 | 1.607 / 59.5 | element 6 |
| 12 | 18.665 | 3.9 | 1.805 / 25.5 | element 7 |
| 13 | 103.807 | d13 | air |  |
| 14 | infinity | 0.984 | air | stop |
| 15 | 54.492 | 3.184 | 1.834 / 37.3 | element 8 |
| 16 | -151.054 | 1.05 | air |  |
| 17 | -34.038 | 1.818 | 1.785 / 26.1 | element 9 |
| 18 | -59.328 | d18 | air |  |
| 19 | 42.022 | 5.795 | 1.541 / 47.2 | element 10 |
| 20 | -71.425 | 0.098 | air |  |
| 21 | 81.622 | 13.049 | 1.517 / 52.2 | element 11 |
| 22 | -23.616 | 1.209 | 1.805 / 25.5 | element 12 |
| 23 | 40.481 | 2 | air |  |
| 24 | -146.646 | 2.5 | 1.622 / 53.1 | element 13 |
| 25 | -38.272 | 0.197 | air |  |
| 26 | 120.413 | 2.5 | 1.785 / 25.7 | element 14 |
| 27 | -124.605 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE III in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 50.838 | mm | 0.8 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE III in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 61.441 | mm | 0.8 | printed | TABLE III in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | TABLE III in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.438 | mm | 0.8 | printed | TABLE III in text.md |
| f_4 | focal length | position 4 | 131 | mm | 0.524 | printed | TABLE III in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 76.395 | mm | 0.8 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals only; the calculated focal lengths and image distances
  agree with the printed ones within 0.6 percent.
- The stop is printed as 0.984 mm in front of surface S14 of the patent; it is a row of its own
  here, so the later surfaces count one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
