# Zoom projection lens for stage lights, 13 elements, 8 to 1 zoom range

- lens: US6046861A/first-embodiment
- source: US6046861A
- example: TABLE 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 25.1206 to 265.4808
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens for a moving stage light by Vari-Lite. It throws the picture of a gate or a
pattern onto a wall about 6 m away. Four lens groups: the first and the last stand still, the two
negative groups between them move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3387.
- Half field: 19 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d12 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|
| 1 | 31.7754 | 38.1 | 10.4394 | 81.1022 | 3.4544 | 6096 |
| 2 | 63.5 | 38.1 | 22.987 | 32.9692 | 39.0398 | 6096 |
| 3 | 127 | 38.1 | 25.9588 | 5.6642 | 63.373 | 6096 |
| 4 | 254 | 38.1 | 1.27 | 14.605 | 79.0702 | 6096 |
| 5 | 25.1206 | 38.1 | 86.45144 | 5.08 | 3.46456 | 6096 |
| 6 | 57.3024 | 38.1 | 50.9016 | 5.08 | 39.0271 | 6096 |
| 7 | 127.66294 | 38.1 | 26.543 | 5.08 | 63.37046 | 6096 |
| 8 | 265.4808 | 38.1 | 1.27 | 5.08 | 79.0702 | 6096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.8977 | 14.351 | 1.6204 / 60.32 | element 1 |
| 2 | -95.8977 | 14.8844 | air |  |
| 3 | -28.5369 | 5.08 | 1.62 / 36.37 | element 2 |
| 4 | -49.95418 | 17.3736 | air |  |
| 5 | -204.24394 | 14.9352 | 1.6204 / 60.32 | element 3 |
| 6 | -53.2638 | 0.508 | air |  |
| 7 | infinity | 5.08 | 1.7174 / 29.51 | element 4 |
| 8 | 70.866 | 6.731 | air |  |
| 9 | 117.2972 | 17.1958 | 1.6204 / 60.32 | element 5 |
| 10 | -117.2972 | 2.1336 | air |  |
| 11 | 68.199 | 16.3322 | 1.5638 / 60.8 | element 6 |
| 12 | -303.5046 | d12 | air |  |
| 13 | -248.5136 | 3.81 | 1.5488 / 45.41 | element 7 |
| 14 | 151.5364 | d14 | air |  |
| 15 | -166.6494 | 7.62 | 1.6204 / 36.37 | element 8 |
| 16 | -59.3852 | 3.175 | 1.5488 / 45.41 | element 9 |
| 17 | 48.26 | 15.5194 | air |  |
| 18 | -41.9608 | 3.175 | 1.5481 / 45.75 | element 10 |
| 19 | -584.2 | d19 | air |  |
| 20 | -265.4554 | 12.6746 | 1.6204 / 60.32 | element 11 |
| 21 | -93.1672 | 0.5334 | air |  |
| 22 | 282.2956 | 20.32 | 1.5231 / 58.57 | element 12 |
| 23 | -133.5024 | 5.588 | 1.7174 / 29.51 | element 13 |
| 24 | -327.1012 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.7754 | mm | 0.127 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 63.5 | mm | 0.254 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | TABLE 1 in text.md |
| f_4 | focal length | position 4 | 254 | mm | 1.02 | printed | TABLE 1 in text.md |
| f_5 | focal length | position 5 | 25.1206 | mm | 0.1 | printed | TABLE 1 in text.md |
| f_6 | focal length | position 6 | 57.3024 | mm | 0.229 | printed | TABLE 1 in text.md |
| f_8 | focal length | position 8 | 265.4808 | mm | 1.06 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- Positions 1 to 4 are the imaging mode, in which the gate is sharp on the wall. In positions 5 to 8
  (non-imaging mode) lens groups 2 and 3 move together, which changes the width of the beam further
  without a sharp picture.
- Spaces 12 and 19 of the first two imaging positions are printed in each other's place (D12 0.136
  and 1.537, D19 0.411 and 0.905). Exchanged as here, the focal lengths are 1.2506 and 2.5007 inches
  as printed, and space 19 agrees with the second list of the table.
- With the object 1.5 inches in front of surface 1 the picture is sharp a little off the printed
  throw of 240 inches; an object about 0.1 inch farther away puts it there at all four imaging
  positions.
- The focal length of position 7 is printed as 5.0261 inches; the spaces give 4.9865 (0.8 % less), so
  it is not used as an expected value.
- The patent gives the tangent of the half angle of the light at the object, 0.36.
- The table was read by an AI from the text of the patent and traced before it was taken.
