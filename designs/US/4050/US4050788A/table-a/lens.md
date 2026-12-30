# Zoom lens, 17 elements, 0.4 to 1.91 mm, f/1.2

- lens: US4050788A/table-a
- source: US4050788A
- example: Table A in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.4 to 1.91
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Basic lens for pancratic
system". It has 17 elements with spherical surfaces only. The focal length is 0.4 to 1.91 mm at
f/1.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.09 behind surface 20, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.175.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d7 | d12 | d14 | d31 |
|---|---|---|---|---|---|
| 1 | 0.4 | 0.038 | 1.204 | 0.024 | 0.4266577 |
| 2 | 1 | 0.763 | 0.368 | 0.135 | 0.4253413 |
| 3 | 1.91 | 1.097 | 0.145 | 0.024 | 0.4224957 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.929 | 0.1 | 1.805 / 25.4 | element 1 |
| 2 | 2.044 | 0.38 | 1.606 / 43.9 | element 2 |
| 3 | infinity | 0.01 | air |  |
| 4 | 2.482 | 0.21 | 1.62 / 60.3 | element 3 |
| 5 | 7.189 | 0.01 | air |  |
| 6 | 1.947 | 0.28 | 1.691 / 54.7 | element 4 |
| 7 | 8.453 | d7 | air |  |
| 8 | 6.21 | 0.05 | 1.691 / 54.7 | element 5 |
| 9 | 0.629 | 0.21 | air |  |
| 10 | -1.112 | 0.05 | 1.62 / 60.3 | element 6 |
| 11 | 0.888 | 0.14 | 1.805 / 25.4 | element 7 |
| 12 | 5.048 | d12 | air |  |
| 13 | -0.782 | 0.05 | 1.744 / 44.8 | element 8 |
| 14 | -1.899 | d14 | air |  |
| 15 | infinity | 0.14 | 1.62 / 60.3 | element 9 |
| 16 | -1.131 | 0.01 | air |  |
| 17 | 2.659 | 0.12 | 1.62 / 60.3 | element 10 |
| 18 | -4.235 | 0.04 | air |  |
| 19 | infinity | 0.25 | 1.517 / 64.2 | element 11 |
| 20 | infinity | 0.14 | air |  |
| 21 | 3.948 | 0.16 | 1.72 / 50.4 | element 12 |
| 22 | -2.475 | 0.01 | air |  |
| 23 | 0.676 | 0.3 | 1.664 / 35.8 | element 13 |
| 24 | -0.835 | 0.05 | 1.805 / 25.4 | element 14 |
| 25 | 2.399 | 0.07 | air |  |
| 26 | -1.295 | 0.11 | 1.847 / 23.8 | element 15 |
| 27 | 0.522 | 0.19 | air |  |
| 28 | 2.482 | 0.17 | 1.713 / 55.8 | element 16 |
| 29 | -0.576 | 0.01 | air |  |
| 30 | 0.7 | 0.12 | 1.641 / 60.1 | element 17 |
| 31 | 1.44 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.4 | mm | 0.006 | printed | Table A in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.006 | printed | Table A in text.md |
| f_3 | focal length | position 3 | 1.91 | mm | 0.006 | printed | Table A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image diagonal 2y = 0.35.
- Surfaces 19 and 20 are the block p (beam splitter to the finder).
- Lengths are for a middle focal length of 1 and have two or three decimals. The calculated short
  focal length is 0.4045 (printed 0.40).
- Radius r9 is 0.620 in the description and 0.629 in the claim, radius r12 is 5.018 and 5.048. The
  values of the claim are used; the later patent US4110005A has them too, and the middle and long
  focal lengths then agree (1.001 and 1.915, printed 1.00 and 1.91).
- In the text the glasses of the cemented lenses L12 to L14 stand one line too low.
- The table was read by an AI from the text of the patent and traced before it was taken.
