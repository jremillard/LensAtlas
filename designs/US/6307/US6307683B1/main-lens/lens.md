# Zoom lens, 22 elements, 6.73 to 134.591 mm

- lens: US6307683B1/main-lens
- source: US6307683B1
- example: Tables 1 and 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.73 to 134.591
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd from the patent "Zoom lens". It has 22 elements with
spherical surfaces only. The focal length is 6.73 to 134.591 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 22.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 | d18 | d21 | d44 |
|---|---|---|---|---|---|
| 1 | 6.73 | 0.802 | 46.882 | 5.531 | 0.01548167 |
| 2 | 26.918 | 31.639 | 12.104 | 9.472 | 0.01478709 |
| 3 | 134.591 | 46.36 | 6.107 | 0.748 | 0.009530247 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -142.579 | 2.127 | 1.80518 / 25.4 | element 1 |
| 2 | 174.496 | 5.024 | air |  |
| 3 | infinity | 6.946 | 1.43387 / 95.2 | element 2 |
| 4 | -104.915 | 0.098 | air |  |
| 5 | 241.507 | 6.709 | 1.43387 / 95.2 | element 3 |
| 6 | -180.138 | 6.366 | air |  |
| 7 | 105.317 | 8.067 | 1.56907 / 71.3 | element 4 |
| 8 | -257.218 | 0.098 | air |  |
| 9 | 54.729 | 5.269 | 1.816 / 46.6 | element 5 |
| 10 | 111.186 | d10 | air |  |
| 11 | 46.269 | 0.655 | 1.834 / 37.2 | element 6 |
| 12 | 12.04 | 5.817 | air |  |
| 13 | -52.555 | 0.655 | 1.8348 / 42.7 | element 7 |
| 14 | 34.693 | 1.162 | air |  |
| 15 | 21.761 | 4.017 | 1.84665 / 23.8 | element 8 |
| 16 | -41.755 | 0.565 | air |  |
| 17 | -27.326 | 0.655 | 1.7725 / 49.6 | element 9 |
| 18 | 67.582 | d18 | air |  |
| 19 | -23.182 | 0.655 | 1.755 / 52.3 | element 10 |
| 20 | 35.351 | 2.029 | 1.84665 / 23.8 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 1.62 | air | stop |
| 23 | 144.426 | 4.132 | 1.55671 / 58.5 | element 12 |
| 24 | -31.731 | 0.098 | air |  |
| 25 | 130.345 | 2.774 | 1.58913 / 61.2 | element 13 |
| 26 | -1773.082 | 0.098 | air |  |
| 27 | 47.466 | 5.801 | 1.51824 / 59 | element 14 |
| 28 | -30.085 | 1.023 | 1.804 / 46.6 | element 15 |
| 29 | -419.733 | 26.2 | air |  |
| 30 | 363.645 | 2.078 | 1.51824 / 59 | element 16 |
| 31 | -84.47 | 0.098 | air |  |
| 32 | 38.957 | 1.023 | 1.8348 / 42.7 | element 17 |
| 33 | 16.895 | 5.776 | 1.51742 / 52.2 | element 18 |
| 34 | -201.143 | 3.764 | air |  |
| 35 | -33.666 | 1.064 | 1.834 / 37.2 | element 19 |
| 36 | 29.213 | 5.416 | 1.48749 / 70.4 | element 20 |
| 37 | -52.422 | 0.098 | air |  |
| 38 | 134.87 | 2.307 | 1.48749 / 70.4 | element 21 |
| 39 | -80.608 | 0.098 | air |  |
| 40 | 44.455 | 6.136 | 1.48749 / 70.4 | element 22 |
| 41 | -31.202 | 9.769 | air |  |
| 42 | infinity | 33 | 1.58267 / 46.5 | prism |
| 43 | infinity | 13.2 | 1.51633 / 64.1 | prism or filter |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.73 | mm | 0.0269 | printed | Tables 1 and 2, in text.md |
| f_2 | focal length | position 2 | 26.918 | mm | 0.108 | printed | Tables 1 and 2, in text.md |
| f_3 | focal length | position 3 | 134.591 | mm | 0.538 | printed | Tables 1 and 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the radius of surface 11 is printed as 48.269 mm. With 46.269 mm the three
  printed focal lengths come out to four digits and the image stays at one place while zooming. The
  index of surface 9 is printed as "1,81600".
- The table was read by an AI from the text of the patent and traced before it was taken.
