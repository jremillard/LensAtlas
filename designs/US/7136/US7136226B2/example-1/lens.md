# Camera lens with a 2x front teleconverter

- lens: US7136226B2/example-1
- source: US7136226B2
- example: Example 1, table 2 in text.md
- type: camera lens with teleconverter
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 137.33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a front teleconverter by Nikon Corporation from the patent "Front teleconverter
lens system". Surfaces 1 to 10 are the teleconverter, which doubles the focal length; one of its
surfaces is diffractive and corrects the color. Surfaces 11 to 39 are the camera lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98 | 8.55057 | 1.5168 / 64.1 | element 1 |
| 2 | 458.8 | 0 | 10001 / -3.453 | diffractive layer |
| 3 | 458.8 | 0.2 | air | asphere |
| 4 | 94.92662 | 12.51787 | 1.497 / 81.61 | element 2 |
| 5 | -218.68467 | 0.88109 | air |  |
| 6 | -222.63964 | 2.5 | 1.84666 / 23.78 | element 3 |
| 7 | -1693.4065 | 40.92394 | air |  |
| 8 | -268.34918 | 4.8733 | 1.84666 / 23.78 | element 4 |
| 9 | -55.70895 | 2 | 1.7725 / 49.61 | element 5 |
| 10 | 51.84267 | 5.55324 | air |  |
| 11 | 112.43514 | 1.3 | 1.84666 / 23.78 | element 6 |
| 12 | 46.604 | 4.1 | 1.788 / 47.38 | element 7 |
| 13 | -1133.2893 | 0.1 | air |  |
| 14 | 33.85568 | 3.15 | 1.49782 / 82.52 | element 8 |
| 15 | 95.74872 | 30.94475 | air |  |
| 16 | 108.3076 | 1.2 | 1.804 / 46.58 | element 9 |
| 17 | 10.00677 | 4.3 | air |  |
| 18 | -29.02213 | 0.9 | 1.72916 / 54.66 | element 10 |
| 19 | 21.5697 | 1.7 | 1.84666 / 23.78 | element 11 |
| 20 | 36.04176 | 0.7 | air |  |
| 21 | 22.21302 | 2.1 | 1.84666 / 23.78 | element 12 |
| 22 | 133.93904 | 2.57196 | air |  |
| 23 | infinity | 0.5 | air | stop |
| 24 | 19.02855 | 3.05 | 1.49782 / 82.52 | element 13 |
| 25 | -26.30218 | 0.2 | air |  |
| 26 | 14.46962 | 4.9 | 1.757 / 47.82 | element 14 |
| 27 | 43.2842 | 0.75 | air |  |
| 28 | -27.13969 | 0.9 | 1.68893 / 31.09 | element 15 |
| 29 | 15.23852 | 1.4085 | air |  |
| 30 | 28.7363 | 0.9 | 1.83481 / 42.72 | element 16 |
| 31 | 10.1303 | 3.85 | 1.51823 / 58.96 | element 17 |
| 32 | -21.21893 | 24.45608 | air |  |
| 33 | 27.67335 | 3 | 1.804 / 46.58 | element 18 |
| 34 | -78.346 | 1 | 1.84666 / 23.78 | element 19 |
| 35 | 103.67959 | 5.56357 | air |  |
| 36 | infinity | 2.76 | 1.51633 / 64.22 | plate |
| 37 | infinity | 2.47 | air |  |
| 38 | infinity | 0.5 | 1.51633 / 64.22 | plate |
| 39 | infinity | 1.27448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 |
|---|---|---|---|
| 3 | 0 | -2.5E-09 | -1E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 1.27448 | mm | 0.02 | printed | Example 1, table 2 in text.md |
| gamma | angular magnification of the front teleconverter | surfaces 1 to 10, small angles | 1.999 |  | 0.005 | printed | text.md, Afocal Magnification M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), one face of which is an asphere with a tiny difference in
  shape.
- The Abbe numbers are calculated from the printed indices at the d, C and F lines.
- The patent does not print the focal length: 137.3 mm with and 69.07 mm without the teleconverter
  are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
