# Telephoto lens with a rear converter lens that doubles its focal length

- lens: US5253112A/embodiment-3
- source: US5253112A
- example: Table 1 and table 4, third embodiment in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 583.76
- f_number: 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nikon Corporation from the patent "Rear conversion lens". It has 20 elements
with spherical surfaces only. The focal length is 583.76 mm at f/5.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 14.4 behind surface 22, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.12 | element 1 |
| 2 | infinity | 0.6 | air |  |
| 3 | 117.2149 | 14.4 | 1.49782 / 82.56 | element 2 |
| 4 | 9900.1393 | 0.3 | air |  |
| 5 | 121.6819 | 16.8 | 1.49782 / 82.56 | element 3 |
| 6 | -409.9357 | 4.1 | air |  |
| 7 | -335.1684 | 4.7 | 1.7495 / 35.19 | element 4 |
| 8 | 478.7001 | 34.7201 | air |  |
| 9 | 105.7846 | 3.5 | 1.696 / 55.61 | element 5 |
| 10 | 35.547 | 14.4 | 1.59319 / 67.87 | element 6 |
| 11 | 180.4641 | 5.0414 | air |  |
| 12 | -13034.117 | 6.6 | 1.80384 / 33.89 | element 7 |
| 13 | -80.5737 | 2.3 | 1.58913 / 61.68 | element 8 |
| 14 | 119.9994 | 5.1 | air |  |
| 15 | -174.1887 | 2.3 | 1.67025 / 57.58 | element 9 |
| 16 | 65.0696 | 15.9559 | air |  |
| 17 | 147.2978 | 7.6 | 1.49782 / 82.56 | element 10 |
| 18 | -71.7509 | 2.5 | air |  |
| 19 | -54.4162 | 2.3 | 1.8045 / 25.49 | element 11 |
| 20 | -175.6164 | 9.4 | air |  |
| 21 | -269.771 | 5.4 | 1.74 / 28.27 | element 12 |
| 22 | -66.8426 | 33.6 | air |  |
| 23 | infinity | 2 | 1.5168 / 64.12 | element 13 |
| 24 | infinity | 20 | air |  |
| 25 | 269.2878 | 3 | 1.59507 / 35.51 | element 14 |
| 26 | -88.9296 | 5.3718 | air |  |
| 27 | -91.3276 | 2 | 1.79668 / 45.42 | element 15 |
| 28 | 23.1208 | 1 | air |  |
| 29 | 27.1235 | 5 | 1.59507 / 35.51 | element 16 |
| 30 | -75.3031 | 6.5887 | air |  |
| 31 | -38.6105 | 2 | 1.84042 / 43.3 | element 17 |
| 32 | 28.3545 | 5.5 | 1.57501 / 41.55 | element 18 |
| 33 | -113.6458 | 5.3967 | air |  |
| 34 | 96.895 | 10 | 1.48749 / 70.24 | element 19 |
| 35 | -27.6202 | 0.2 | air |  |
| 36 | -353.8109 | 2.5 | 1.78797 / 47.53 | element 20 |
| 37 | 167.2263 | 80.9255 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ML | focal length of the objective | surfaces 1 to 24 alone | 294 | mm | 1.2 | printed | text in front of table 1 |
| f_R | focal length of the converter lens | surfaces 25 to 37 alone | -159.237 | mm | 0.05 | printed | table 4 |
| fg_1 | focal length of a part of the converter lens | surfaces 25 to 30 alone | -391.635 | mm | 0.01 | printed | table 4 |
| fg_2 | focal length of a part of the converter lens | surfaces 31 to 33 alone | -39.039 | mm | 0.01 | printed | table 4 |
| fg_3 | focal length of a part of the converter lens | surfaces 34 to 37 alone | 64.344 | mm | 0.01 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 24 are the telephoto lens of table 1, surfaces 25 to 37 the converter lens, which
  doubles its focal length.
- The text puts the stop 19.2 mm in front of surface 23.
- All focal lengths of the converter follow exactly. The printed image distance 82.67 mm and the
  magnification 2.0 need an objective that images 0.44 mm farther away than table 1 gives (the same
  amount for all four converters); one number of table 1 has a small misprint that could not be
  found.
- The table was read by an AI from the text of the patent and traced before it was taken.
