# Zoom lens, 8 elements, 36.2 to 101.03 mm

- lens: US4818082A/table-1
- source: US4818082A
- example: Table 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.03
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Compact wide-angle close-focus SLR zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 36.2 to 101.03 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15, diameter 10.53.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d9 | d14 | d15 |
|---|---|---|---|---|---|
| 1 | 36.2 | 43.94 | 0.5 | 1 | 41 |
| 2 | 49.94 | 26 | 1.71 | 3 | 47.62 |
| 3 | 101.03 | 0.57 | 8.23 | 8.5 | 69.03 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 104.8 | 2 | 1.8061 / 33.3 | 19.44 | element 1 |
| 2 | 24.03 | 10.33 | air | 16.59 |  |
| 3 | -39.33 | 2 | 1.834 / 37.3 | 16.59 | element 2 |
| 4 | -130.03 | 0.1 | air | 17.395 |  |
| 5 | 176.34 | 5 | 1.80518 / 25.5 | 17.86 | element 3 |
| 6 | -59.04 | d6 | air | 17.95 |  |
| 7 | 36.02 | 6.65 | 1.64 / 60.2 | 13.17 | element 4 |
| 8 | -35.1 | 1.4 | 1.84666 / 23.8 | 12.975 | element 5 |
| 9 | -63.03 | d9 | air | 12.83 |  |
| 10 | 18.81 | 6 | 1.48749 / 70.4 | 9.565 | element 6 |
| 11 | 34.18 | 7.3 | air | 8.19 |  |
| 12 | -111.03 | 1 | 1.8042 / 46.5 | 6.315 | element 7 |
| 13 | 10.86 | 3.5 | 1.50137 / 56.3 | 5.915 | element 8 |
| 14 | -168.92 | d14 | air | 5.85 |  |
| 15 | infinity | d15 | air | 5.265 | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41 | mm | 0.3 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 49.94 | mm | 0.2 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.62 | mm | 0.3 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 101.03 | mm | 0.404 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.03 | mm | 0.3 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the table prints the clear aperture of every surface. The semi-diameters are half of
  them, and the clear aperture of the diaphragm is taken as the stop diameter. No F-number is
  printed.
- Field: the patent says that the lens is dimensioned for the 24 x 36 mm format with a diagonal of
  43.26 mm; half of that is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
