# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US3984155A/claim-2
- source: US3984155A
- example: Claim 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact lens system having a long back
focal length and a large relative aperture". It has 7 elements with spherical surfaces only. The
focal length is 1 mm at f/1.4, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.166 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8121 | 0.0772 | 1.8061 / 40.9 | element 1 |
| 2 | 2.9863 | 0.0023 | air |  |
| 3 | 0.4397 | 0.0878 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6942 | 0.0454 | air |  |
| 5 | 0.8082 | 0.0261 | 1.78472 / 25.7 | element 3 |
| 6 | 0.29 | 0.332 | air |  |
| 7 | -0.3007 | 0.0261 | 1.78472 / 25.7 | element 4 |
| 8 | -0.7514 | 0.0712 | 1.8061 / 40.9 | element 5 |
| 9 | -0.477 | 0.0019 | air |  |
| 10 | -0.8 | 0.0944 | 1.713 / 53.9 | element 6 |
| 11 | -0.4347 | 0.0023 | air |  |
| 12 | 2.0815 | 0.0616 | 1.713 / 53.9 | element 7 |
| 13 | -1.6221 | 0.740923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Claim 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7388 | mm | 0.006 | printed | lens table of Claim 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 45 degrees for the lenses of this invention, not for
  this table alone.
- Stop: the text calls surface 7 the one immediately after the stop. The middle of the space is
  taken.
