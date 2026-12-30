# Camera lens, 12 elements, 45.06 mm, f/2.8

- lens: US5936779A/embodiment-2
- source: US5936779A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.06
- f_number: 2.8
- half_field_deg: 15.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 12 elements with
spherical surfaces only. The focal length is 45.06 mm at f/2.8, with a half field of 15.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.2609 | 4.764 | 1.71615 / 53.84 | element 1 |
| 2 | -125.1618 | 0.15 | air |  |
| 3 | 19.8663 | 2.502 | 1.48915 / 70.2 | element 2 |
| 4 | 13.5083 | 5.441 | air |  |
| 5 | -29.2844 | 2 | 1.67158 / 33.04 | element 3 |
| 6 | 37.5423 | 1.915 | air |  |
| 7 | -149.5157 | 4.818 | 1.48915 / 70.2 | element 4 |
| 8 | 38.7128 | 0.15 | air |  |
| 9 | 30.568 | 3.5 | 1.85504 / 23.78 | element 5 |
| 10 | -84.1974 | 1.694 | air |  |
| 11 | infinity | 3.791 | air | stop |
| 12 | -35.5927 | 7.268 | 1.48915 / 70.2 | element 6 |
| 13 | -14.0205 | 2 | 1.63004 / 35.7 | element 7 |
| 14 | -25.879 | 12.502 | air |  |
| 15 | -39.1822 | 3.65 | 1.80642 / 34.97 | element 8 |
| 16 | 65.3397 | 7.151 | 1.48915 / 70.2 | element 9 |
| 17 | -29.9939 | 8.891 | air |  |
| 18 | 94.2482 | 11.336 | 1.48915 / 70.2 | element 10 |
| 19 | -26.0615 | 2.35 | 1.54212 / 59.57 | element 11 |
| 20 | -50.0229 | 2 | air |  |
| 21 | 81.4808 | 4.179 | 1.48915 / 70.2 | element 12 |
| 22 | -659.6414 | 1.8 | air |  |
| 23 | infinity | 2 | 1.51825 / 64.15 | glass block |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 18 | 1.51825 / 64.15 | glass block |
| 26 | infinity | 4 | air |  |
| 27 | infinity | 55 | 1.58566 / 46.33 | glass block |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 10 | 1.51825 / 64.15 | glass block |
| 30 | infinity | 1.123961 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.06 | mm | 0.18 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass block is the prism or filter in front of the picture; everything is listed as plane
  plates.
- Space 12 is printed as "-7.268" and block 25 as "1.8000"; 7.268 and 18.000 (as in embodiments 3 to
  7) give the printed focal length.
- Rows 8 and 10 carry wrong numbers in the text (r6, r1).
- The table was read by an AI from the text of the patent and traced before it was taken.
