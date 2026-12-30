# Camera lens, 11 elements, 100 mm, f/2

- lens: US4311367A/embodiment-2
- source: US4311367A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 11
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.58 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 379.128 | 17.122 | 1.66557 / 53.3 | element 1 |
| 2 | 1977.151 | 0.815 | air |  |
| 3 | 203.113 | 17.937 | 1.713 / 53.9 | element 2 |
| 4 | 60.089 | 13.657 | air |  |
| 5 | 128.617 | 5.3 | 1.6968 / 55.6 | element 3 |
| 6 | 64.003 | 15.083 | air |  |
| 7 | 247.45 | 26.906 | 1.65844 / 50.8 | element 4 |
| 8 | -2561.328 | 0.408 | air |  |
| 9 | 157.479 | 4.484 | 1.6968 / 55.6 | element 5 |
| 10 | 93.762 | 8.969 | air |  |
| 11 | 125.461 | 31.39 | 1.7495 / 35 | element 6 |
| 12 | -933.541 | 8.153 | air |  |
| 13 | -1844.376 | 20.791 | 1.56384 / 60.8 | element 7 |
| 14 | -93.15 | 19.16 | air |  |
| 15 | -114.145 | 9.784 | 1.74443 / 49.4 | element 8 |
| 16 | -102.73 | 3.261 | 1.80518 / 25.5 | element 9 |
| 17 | 226.659 | 5.137 | air |  |
| 18 | -696.014 | 13.86 | 1.7481 / 52.3 | element 10 |
| 19 | -92.233 | 8.153 | air |  |
| 20 | 619.643 | 15.083 | 1.6968 / 55.6 | element 11 |
| 21 | -186.5 | 153.84 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 153.84 | mm | 0.6 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Claim 6 prints this lens again with other signs and one other radius (r_4 = -60.089, r_5 =
  -128.617, r_7 = -247.45, r_17 = -226.659, r_21 = -210.5). Those do not give the printed focal
  length and back focal length; the numbers of the description do, to four digits.
- Focusing: at the printed magnification of 1/30 the space d19 becomes 4.627. Then the image stays
  in its place at a calculated magnification of 1/30.1.
- Stop: the text says that it is behind the positive lens and in front of the hollow lens of the
  rear group. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
