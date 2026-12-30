# Microscope objective with camera lens, 10x, for large fields, 26 elements

- lens: US11029507B2/example-2
- source: US11029507B2
- example: Example 2, table 2 in text.md
- type: microscope objective
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A dry microscope lens by Olympus with a variable stop, made to scan samples in pieces with a camera.
A first group sends out parallel light and a second group forms the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.534777 from surface 1.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.7874 | 13.203 | 1.883 / 40.76 |  |
| 2 | -17.4245 | 0.2 | air |  |
| 3 | -25.074 | 7.2662 | 1.43875 / 94.66 |  |
| 4 | -19.0267 | 0.2 | air |  |
| 5 | -64.3046 | 6.834 | 1.43875 / 94.66 |  |
| 6 | -29.4799 | 0.2 | air |  |
| 7 | -117.2814 | 5.6382 | 1.43875 / 94.66 |  |
| 8 | -45.0975 | 0.2 | air |  |
| 9 | 44.5879 | 17.8815 | 1.43875 / 94.66 |  |
| 10 | -39.569 | 2 | 1.63775 / 42.41 |  |
| 11 | 67.8914 | 12.971 | 1.43875 / 94.66 |  |
| 12 | -49.2804 | 0.2 | air |  |
| 13 | 64.4278 | 2 | 1.63775 / 42.41 |  |
| 14 | 22.0518 | 15.3764 | 1.43875 / 94.66 |  |
| 15 | -225.59 | 2.61 | air |  |
| 16 | infinity | 2.5 | air | stop |
| 17 | 48.5822 | 2 | 1.63775 / 42.41 |  |
| 18 | 20.7164 | 12.29 | 1.43875 / 94.66 |  |
| 19 | -87.6362 | 1.7451 | air |  |
| 20 | -73.6626 | 2 | 1.673 / 38.15 |  |
| 21 | 88.9031 | 10.0784 | air |  |
| 22 | -23.2057 | 2 | 1.48749 / 70.23 |  |
| 23 | -87.5439 | 7.1224 | 1.738 / 32.26 |  |
| 24 | -28.6909 | 0.2 | air |  |
| 25 | 116.0267 | 4.7829 | 1.63775 / 42.41 |  |
| 26 | -105.5646 | 28.0817 | air |  |
| 27 | -24.739 | 2 | 1.497 / 81.54 |  |
| 28 | -49.0927 | 8.2741 | air |  |
| 29 | -21.4764 | 2 | 1.497 / 81.54 |  |
| 30 | -638.2134 | 3.2198 | 1.63775 / 42.41 |  |
| 31 | -21.6251 | 1.5 | air |  |
| 32 | 16.6718 | 3.4023 | 1.48749 / 70.23 |  |
| 33 | 45.568 | 5.5449 | air |  |
| 34 | -61.309 | 2.8133 | 1.65412 / 39.68 |  |
| 35 | -23.7084 | 2.2181 | 1.5927 / 35.31 |  |
| 36 | 11.2792 | 3.1496 | air |  |
| 37 | infinity | 20 | 1.56883 / 56.36 |  |
| 38 | infinity | 2.1424 | air |  |
| 39 | -59.545 | 2 | 1.497 / 81.54 |  |
| 40 | -46.6395 | 2 | 1.65412 / 39.68 |  |
| 41 | 36.8452 | 6.815 | air |  |
| 42 | -151.106 | 6.5266 | 1.43875 / 94.93 |  |
| 43 | -20.1708 | 0.2 | air |  |
| 44 | -82.8114 | 6.4615 | 1.48749 / 70.23 |  |
| 45 | -21.6367 | 7.5584 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 7.5584 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- No focal length, magnification or numerical aperture is printed in the text for this example.

## Notes

- The patent does not print the distance of the specimen. 2.535 mm in air is calculated from the
  printed distance of the image. The magnification is then exactly 10.000, which shows that the lens
  has 10x and works in air.
- Stop: surface 16 is the only plane in air inside the lens; it is the variable stop that the text
  puts behind the first two cemented lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
