# Zoom lens, 12 elements, 39.946 to 102.429 mm, f/4.66 to 6.38

- lens: US4822152A/embodiment-7
- source: US4822152A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.946 to 102.429
- f_number: 4.66 to 6.38
- half_field_deg: 28.4385 to 11.9255
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements and 1 aspheric surface. The focal length is 39.946 to 102.429 mm at
f/4.66 to 6.38, with a half field of 28.4385 to 11.9255 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 39.946 | 4.66 | 28.4385 | 2.256 | 11.539 | 17.353 | 11.61446 |
| 2 | 63.945 | not given | not given | 6.806 | 6.989 | 9.944 | 29.41109 |
| 3 | 102.429 | 6.38 | 11.9255 | 10.995 | 2.8 | 3.935 | 55.25321 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.7211 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 48.5588 | 0.88 | air |  |
| 3 | 167.0763 | 3.57 | 1.6968 / 55.52 | element 2 |
| 4 | -189.4483 | 0.2 | air |  |
| 5 | 29.562 | 4.5 | 1.53358 / 51.56 | element 3 |
| 6 | -170.1935 | d6 | air |  |
| 7 | -51.6606 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 18.5047 | 2.85 | 1.80518 / 25.43 | element 5 |
| 9 | 159.0754 | 1.9 | air |  |
| 10 | -50.8129 | 1.3 | 1.72916 / 54.68 | element 6 |
| 11 | 642.0467 | d11 | air |  |
| 12 | infinity | 1.9126 | air | stop |
| 13 | 163.0487 | 2.5985 | 1.6393 / 44.88 | element 7 |
| 14 | -28.6154 | 0.1624 | air |  |
| 15 | 20.1618 | 3.432 | 1.56873 / 63.16 | element 8 |
| 16 | -77.5756 | 1.15 | air |  |
| 17 | -24.5784 | 1.6178 | 1.80518 / 25.43 | element 9 |
| 18 | 37.0934 | 2.3623 | air |  |
| 19 | 1004.5794 | 3.2322 | 1.56444 / 43.78 | element 10 |
| 20 | -18.5727 | d20 | air |  |
| 21 | -45.8923 | 3.65 | 1.7847 / 26.3 | element 11 |
| 22 | -20.318 | 2.6559 | air | asphere |
| 23 | -16.0969 | 1.6014 | 1.7859 / 44.18 | element 12 |
| 24 | 421.4819 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -7.5814E-07 | -3.655E-08 | 3.5896E-10 | -1.6527E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.946 | mm | 0.16 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 102.429 | mm | 0.41 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for the middle position.
- Claim 17 repeats this table with 1.68680 for the index of element 2 and 348.9483 for radius 1. The
  values of the description (1.69680, 348.7211) are taken: they give the printed focal lengths
  within 0.001 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.005 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
