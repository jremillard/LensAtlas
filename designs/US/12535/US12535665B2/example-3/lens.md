# Projection zoom lens with intermediate picture, 7 times

- lens: US12535665B2/example-3
- source: US12535665B2
- example: Example 3, tables 7A to 10 in text.md
- type: projection lens
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a large projector. The rear part makes a real picture inside the lens, the front part,
a zoom of 5 to 7 times, throws it onto the screen. By FUJIFILM Corporation, from the patent "Zoom
lens, projection type display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 41.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d13 | d15 | d21 | d26 | d52 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -12.43 | 2.3 | 43.2 | 0.5 | 33.08 | 54.68 | 0.5 | 32.82 | 2.09 | 0.73 | 1.0179 |
| 2 | -23.98 | 2.3 | 25.9 | 16.06 | 4.61 | 17.14 | 21.4 | 32.75 | 24 | 8.44 | 1.0179 |
| 3 | -49.7 | 2.3 | 13.3 | 33.49 | 2.71 | 7.28 | 14.97 | 17.3 | 38.64 | 10 | 1.0179 |
| 4 | -86.98 | 2.3 | 7.6 | 45.11 | 2.12 | 13.93 | 3.47 | 0.5 | 47.62 | 11.63 | 1.0179 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.2585 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 56.0347 | 14.1242 | 1.618 / 63.33 | cemented, element 2 |
| 3 | 223.5799 | 0.2 | air |  |
| 4 | 58.0583 | 6.561 | 1.83481 / 42.74 | element 3 |
| 5 | 96.3039 | d5 | air |  |
| 6 | 90.9179 | 1.5009 | 1.8707 / 40.73 | element 4 |
| 7 | 21.2937 | 12.5459 | air |  |
| 8 | -73.5026 | 1.2 | 1.7645 / 49.1 | element 5, asphere |
| 9 | 38.1789 | d9 | air | asphere |
| 10 | 54.4854 | 4.548 | 1.744 / 44.79 | element 6 |
| 11 | 1699.4154 | d11 | air |  |
| 12 | -37.2267 | 1.7663 | 1.84666 / 23.78 | element 7 |
| 13 | -43.3484 | d13 | air |  |
| 14 | 1432.0173 | 4.1617 | 1.80809 / 22.76 | element 8 |
| 15 | -69.1587 | d15 | air |  |
| 16 | 96.2804 | 8.9228 | 1.53775 / 74.7 | element 9 |
| 17 | -31.3615 | 2.6363 | 1.58144 / 40.75 | cemented, element 10 |
| 18 | -84.8862 | 0.1991 | air |  |
| 19 | 68.2174 | 1.2007 | 1.7725 / 49.6 | element 11 |
| 20 | 33.4208 | 7.2758 | 1.497 / 81.61 | cemented, element 12 |
| 21 | -258.5836 | d21 | air |  |
| 22 | -103.8693 | 1.2006 | 1.84666 / 23.78 | element 13 |
| 23 | 51.6471 | 11.2368 | air |  |
| 24 | 275.7723 | 10.6465 | 1.618 / 63.33 | element 14 |
| 25 | -28.5714 | 1.3006 | 1.84666 / 23.78 | cemented, element 15 |
| 26 | -72.9126 | d26 | air |  |
| 27 | 375.4225 | 5.5753 | 1.72916 / 54.68 | element 16 |
| 28 | -90.2535 | 0.1999 | air |  |
| 29 | 50.7825 | 5.3357 | 1.755 / 52.32 | element 17 |
| 30 | 126.7048 | 74.9991 | air |  |
| 31 | -27.9442 | 1.2004 | 1.53172 / 48.84 | element 18 |
| 32 | 50.2263 | 2.8158 | air |  |
| 33 | 322.8223 | 5.6397 | 1.83481 / 42.72 | element 19 |
| 34 | -34.0694 | 7.6376 | air |  |
| 35 | 26.4833 | 7.9177 | 1.52841 / 76.45 | element 20 |
| 36 | -76.2622 | 1.7225 | air |  |
| 37 | 21.0715 | 6.1411 | 1.52841 / 76.45 | element 21 |
| 38 | -67.5506 | 0.1535 | air |  |
| 39 | -58.3464 | 3.5576 | 1.60342 / 38.03 | element 22 |
| 40 | 12.3943 | 8.5676 | air |  |
| 41 | infinity | 2.7373 | air | stop |
| 42 | -11.6662 | 5.7551 | 1.7495 / 35.33 | element 23 |
| 43 | 80.528 | 0.101 | air |  |
| 44 | 91.6762 | 5.2326 | 1.53775 / 74.7 | element 24 |
| 45 | -18.3033 | 0.2007 | air |  |
| 46 | 72.5344 | 5.3813 | 1.497 / 81.61 | element 25 |
| 47 | -26.7393 | 27.2503 | air |  |
| 48 | 58.8989 | 3.9002 | 1.85896 / 22.73 | element 26 |
| 49 | 2380.3219 | 12.34 | air |  |
| 50 | infinity | 23 | 1.51633 / 64.14 | element 27 |
| 51 | infinity | 3 | 1.48749 / 70.44 | cemented, element 28 |
| 52 | infinity | d52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|
| 8 | 0 | 5.450003E-06 | 4.392814E-08 | -4.684611E-08 | 2.098899E-09 | -2.552139E-11 |
| 9 | 0 | 7.376274E-08 | -3.007235E-07 | -1.359937E-08 | 2.403723E-10 | 1.760659E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -12.43 | mm | 0.037 | printed | Example 3, tables 7A to 10 in text.md |
| f_2 | focal length | position 2 | -23.98 | mm | 0.072 | printed | Example 3, tables 7A to 10 in text.md |
| f_3 | focal length | position 3 | -49.7 | mm | 0.15 | printed | Example 3, tables 7A to 10 in text.md |
| f_4 | focal length | position 4 | -86.98 | mm | 0.26 | printed | Example 3, tables 7A to 10 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1.0179 | mm | 0.03 | printed | Example 3, tables 7A to 10 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1.0179 | mm | 0.03 | printed | Example 3, tables 7A to 10 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 1.0179 | mm | 0.03 | printed | Example 3, tables 7A to 10 in text.md |
| image_4 | distance of the image from the last surface | position 4 | 1.0179 | mm | 0.03 | printed | Example 3, tables 7A to 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints KA = 1 for a sphere (1 + K). The table here has the usual K, one less.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- A second set of moving spaces for a screen at a magnification of 150 times is printed and not
  given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
