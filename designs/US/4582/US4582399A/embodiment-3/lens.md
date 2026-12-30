# Zoom lens, 12 elements, 76 to 146 mm, f/3.6

- lens: US4582399A/embodiment-3
- source: US4582399A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 76 to 146
- f_number: 3.6
- magnification: 0 and -1/50
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 76 to 146 mm at f/3.6. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 76 | infinity | 3.6 | 2.316 | 21.452 | 11.069 | 51.26846 |
| 2 | 77.928 | 3756.8 | not given | 5.929 | 21.452 | 11.069 | 51.26844 |
| 3 | 146 | infinity | 3.6 | 31.938 | 0.63 | 2.269 | 51.30853 |
| 4 | 144.88 | 7509.4 | not given | 33.718 | 0.63 | 2.269 | 51.30851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.8824 | 6.5 | 1.62041 / 60.27 | element 1 |
| 2 | -106.7019 | 2.5 | 1.78472 / 25.71 | element 2 |
| 3 | -602.4131 | 0.2 | air |  |
| 4 | 191.3289 | 4 | 1.58913 / 60.97 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -111.4801 | 4 | 1.84666 / 23.88 | element 4 |
| 7 | -43.1454 | 1.7 | 1.48749 / 70.15 | element 5 |
| 8 | 54.7964 | 4.7 | air |  |
| 9 | -41.3299 | 1.4 | 1.54771 / 62.83 | element 6 |
| 10 | 141.4656 | d10 | air |  |
| 11 | 118.5101 | 6.5 | 1.48749 / 70.15 | element 7 |
| 12 | -27.0792 | 2 | 1.74077 / 27.79 | element 8 |
| 13 | -48.834 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 23.5727 | 6.7 | 1.48749 / 70.15 | element 9 |
| 16 | 403.4998 | 0.7 | air |  |
| 17 | 911.4731 | 2.1369 | 1.834 / 37.16 | element 10 |
| 18 | 111.1759 | 19.7725 | air |  |
| 19 | 60.8755 | 3.2 | 1.6398 / 34.43 | element 11 |
| 20 | -328.0102 | 3.7 | air |  |
| 21 | -19.8174 | 2 | 1.83481 / 42.72 | element 12 |
| 22 | -37.8971 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76 | mm | 0.304 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 146 | mm | 0.584 | printed | Embodiment 3 in text.md |
| m_2 | magnification | position 2 | -0.02 |  | 0.05 | printed | Embodiment 3 and the text on focusing in text.md |
| m_4 | magnification | position 4 | -0.02 |  | 0.05 | printed | Embodiment 3 and the text on focusing in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a second value of d5 at each end for focusing to the magnification 1/50, with
  the first group moved to the front. The object distance of these positions is not printed; it is
  calculated so that the image stays in its place, and gives the magnification 1/50 within 4
  percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
