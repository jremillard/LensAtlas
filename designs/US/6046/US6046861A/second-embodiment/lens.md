# Zoom projection lens for stage lights, 13 elements, 8 to 1 zoom range

- lens: US6046861A/second-embodiment
- source: US6046861A
- example: TABLE 2 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 22.7584 to 254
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
- Numerical aperture at the object 0.2961.
- Half field: 19 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d12 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|
| 1 | 31.75 | 38.1 | 37.2364 | 49.5808 | 0.127 | 5842 |
| 2 | 63.5 | 38.1 | 37.9984 | 15.0622 | 33.8582 | 5842 |
| 3 | 127 | 38.1 | 28.2194 | 1.397 | 57.3278 | 5842 |
| 4 | 254 | 38.1 | 0.127 | 15.621 | 71.1962 | 5842 |
| 5 | 22.7584 | 38.1 | 84.2772 | 2.54 | 0.127 | 5842 |
| 6 | 55.83174 | 38.1 | 50.546 | 2.54 | 33.8836 | 5842 |
| 7 | 129.11836 | 38.1 | 27.0764 | 2.54 | 57.3278 | 5842 |
| 8 | 254 | 38.1 | 0.127 | 15.621 | 71.1962 | 5842 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.68894 | 12.7 | 1.6204 / 60.32 | element 1 |
| 2 | -81.68894 | 7.0866 | air |  |
| 3 | -23.67026 | 5.08 | 1.7618 / 26.53 | element 2 |
| 4 | infinity | 4.7752 | air |  |
| 5 | infinity | 15.24 | 1.6204 / 60.32 | element 3 |
| 6 | -36.53028 | 0.127 | air |  |
| 7 | 169.42308 | 5.588 | 1.7847 / 26.76 | element 4 |
| 8 | 79.629 | 4.3942 | air |  |
| 9 | 563.8292 | 9.525 | 1.67 / 47.11 | element 5 |
| 10 | -71.6788 | 0.254 | air |  |
| 11 | 71.6788 | 9.525 | 1.67 / 47.11 | element 6 |
| 12 | -563.8292 | d12 | air |  |
| 13 | 1387.0686 | 3.175 | 1.7618 / 26.53 | element 7 |
| 14 | 62.992 | d14 | air |  |
| 15 | 101.4222 | 8.9408 | 1.7847 / 26.76 | element 8 |
| 16 | -41.9608 | 3.048 | 1.67 / 47.11 | element 9 |
| 17 | 41.9608 | 12.192 | air |  |
| 18 | -32.9946 | 3.81 | 1.7847 / 26.76 | element 10 |
| 19 | -113.919 | d19 | air |  |
| 20 | -270.3322 | 13.0302 | 1.6204 / 60.32 | element 11 |
| 21 | -101.4222 | 0.254 | air |  |
| 22 | infinity | 21.6662 | 1.5168 / 64.17 | element 12 |
| 23 | -78.5622 | 6.35 | 1.7059 / 30.3 | element 13 |
| 24 | -118.8466 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.75 | mm | 0.127 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 63.5 | mm | 0.254 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | TABLE 2 in text.md |
| f_4 | focal length | position 4 | 254 | mm | 1.02 | printed | TABLE 2 in text.md |
| f_5 | focal length | position 5 | 22.7584 | mm | 0.091 | printed | TABLE 2 in text.md |
| f_6 | focal length | position 6 | 55.83174 | mm | 0.223 | printed | TABLE 2 in text.md |
| f_7 | focal length | position 7 | 129.11836 | mm | 0.516 | printed | TABLE 2 in text.md |
| f_8 | focal length | position 8 | 254 | mm | 1.02 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- Positions 1 to 4 are the imaging mode, in which the gate is sharp on the wall. In positions 5 to 8
  (non-imaging mode) lens groups 2 and 3 move together, which changes the width of the beam further
  without a sharp picture.
- Radii 12 and 20 are printed without a minus sign (22.198 and 10.643 inches). All combinations of
  signs were tried: only these two minus signs give the printed focal lengths at all eight
  positions, within 0.03 %.
- The patent gives the tangent of the half angle of the light at the object, 0.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
