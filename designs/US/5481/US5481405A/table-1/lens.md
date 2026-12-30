# Zoom lens for microfilm printers, 12 elements, 49.86 to 195.28 mm, f/5 to f/20

- lens: US5481405A/table-1
- source: US5481405A
- example: Table 1 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.86 to 195.28
- f_number: 5 to 20
- magnification: -1/32 to -1/6.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minnesota Mining and Manufacturing Company (3M) that enlarges microfilm 6.8 to 32
times onto a screen or print. It has 12 elements with spherical surfaces only. The table runs from
the screen to the film; the film lies on the back of the last glass plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d12 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 49.86 | 1506.821 | 5 | 4.5151 | 69.9953 | 48.7076 | -0.07169491 |
| 2 | 101.73 | 1513.322 | 11 | 5.1416 | 23.7738 | 87.8015 | -0.2005359 |
| 3 | 195.28 | 1459.581 | 20 | 10.5117 | 2.0005 | 157.9455 | -0.2747188 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.373 | 4.27 | 1.805 / 25.5 | element 1 |
| 2 | 58.56 | 17.216 | 1.62 / 60.3 | element 2 |
| 3 | -227.42 | 7.019 | air |  |
| 4 | 62.3 | 5.01 | 1.697 / 55.5 | element 3 |
| 5 | 66.815 | d5 | air |  |
| 6 | 99.225 | 3.505 | 1.834 / 37.3 | element 4 |
| 7 | 37.495 | 9.218 | air |  |
| 8 | -52.9 | 3.1 | 1.557 / 58.7 | element 5 |
| 9 | 47.1 | 5.157 | 1.847 / 23.8 | element 6 |
| 10 | -176.13 | 3.157 | air |  |
| 11 | -43.752 | 2.822 | 1.697 / 55.5 | element 7 |
| 12 | -235.745 | d12 | air |  |
| 13 | 48.996 | 4.003 | 1.697 / 55.5 | element 8 |
| 14 | -353.777 | 2.806 | air |  |
| 15 | infinity | 2.007 | air | stop |
| 16 | 45.909 | 4.12 | 1.557 / 58.7 | element 9 |
| 17 | -54.42 | 10.151 | 1.834 / 37.3 | element 10 |
| 18 | 97.21 | 4.188 | air |  |
| 19 | 96.865 | 7.206 | 1.805 / 25.5 | element 11 |
| 20 | 33.79 | 2.007 | air |  |
| 21 | -1062.755 | 3.506 | 1.589 / 61.2 | element 12 |
| 22 | -62.527 | 5.35 | air |  |
| 23 | 44.17 | 7.983 | 1.569 / 63.2 | element 13 |
| 24 | 57.142 | 3.16 | 1.673 / 32.1 | element 14 |
| 25 | 128.76 | d25 | air |  |
| 26 | infinity | 3 | 1.517 / 64.2 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.86 | mm | 0.199 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 101.73 | mm | 0.407 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 195.28 | mm | 0.781 | printed | Table 1 in text.md |
| magnification_1 | magnification | position 1 | -0.03125 |  | 0.00031 | printed | Table 2 in text.md |
| magnification_2 | magnification | position 2 | -0.066667 |  | 0.00067 | printed | Table 2 in text.md |
| magnification_3 | magnification | position 3 | -0.14706 |  | 0.0015 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent fixes the distance between screen and film at 1750 mm. The object distances in the
  table are calculated from that. The image then falls within 0.3 mm of the back of the plate, where
  the film lies, and the magnifications come out within 0.5 %.
- Indexes are printed with three decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
