# Zoom lens, 16 elements, 28.92 to 102.02 mm, f/4.5 to 7.625

- lens: US5331463A/embodiment-2
- source: US5331463A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.92 to 102.02
- f_number: 4.5 to 7.625
- half_field_deg: 36.8 to 11.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 16
elements and 1 aspheric surface. The focal length is 28.92 to 102.02 mm at f/4.5 to 7.625, with a
half field of 36.8 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d26 | d31 |
|---|---|---|---|---|---|---|
| 1 | 28.92 | 4.5 | 36.8 | 1.25 | 12.853 | 9.53454 |
| 2 | 54.39 | not given | not given | 15.54 | 5.873 | 29.4044 |
| 3 | 102.02 | 7.625 | 11.97 | 20.97 | 1.207 | 68.84635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.5283 | 1.25 | 1.741 / 52.68 | element 1 |
| 2 | 8479.1527 | 1.0288 | air |  |
| 3 | 109.7348 | 2.2603 | 1.53172 / 48.9 | element 2 |
| 4 | -234.4198 | 0.75 | air |  |
| 5 | -104.1899 | 0.85 | 1.834 / 37.16 | element 3 |
| 6 | 35.3417 | 0.3 | air |  |
| 7 | 39.3253 | 4.5192 | 1.65844 / 50.86 | element 4 |
| 8 | -20126.4985 | 0.12 | air |  |
| 9 | 38.2462 | 5.5542 | 1.6583 / 53.44 | element 5 |
| 10 | -81.993 | d10 | air |  |
| 11 | 161.3593 | 0.5 | 1.7859 / 44.18 | element 6 |
| 12 | 12.1902 | 0.7721 | air |  |
| 13 | 20.1078 | 3.1941 | 1.7847 / 26.22 | element 7 |
| 14 | -324.9518 | 2.9127 | air |  |
| 15 | -12.294 | 0.6569 | 1.6583 / 53.44 | element 8 |
| 16 | -14.248 | 2.5569 | air |  |
| 17 | infinity | 3.4906 | air | stop |
| 18 | -39.4065 | 1.9818 | 1.5927 / 35.29 | element 9 |
| 19 | -23.5086 | 1.0128 | air |  |
| 20 | -77.1442 | 2.2237 | 1.50137 / 56.4 | element 10 |
| 21 | -27.378 | 0.12 | air |  |
| 22 | 71.2472 | 0.85 | 1.84666 / 23.78 | element 11 |
| 23 | 17.8516 | 4.0993 | 1.60881 / 58.94 | element 12 |
| 24 | -19.8521 | 0.85 | air |  |
| 25 | -20.0533 | 1.5717 | 1.7725 / 49.66 | element 13 |
| 26 | -21.5906 | d26 | air |  |
| 27 | -49.9729 | 3.4179 | 1.78472 / 25.71 | element 14 |
| 28 | -20.4693 | 2.653 | air |  |
| 29 | -13.9632 | 0.1 | 1.52492 / 51.77 | element 15, asphere |
| 30 | -14.05 | 0.9444 | 1.7859 / 44.18 | element 16 |
| 31 | 57.0622 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | 0 | 4.6567E-05 | 1.6608E-07 | -4.0245E-10 | 7.614E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.92 | mm | 0.116 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 54.39 | mm | 0.218 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.02 | mm | 0.408 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0046 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
