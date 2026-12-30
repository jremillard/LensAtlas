# Camera lens, 10 elements, 1 mm, f/2

- lens: US3976365A/embodiment-4
- source: US3976365A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture, ultra wide angle
photographic lens system". It has 10 elements with spherical surfaces only. The focal length is 1 mm
at f/2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0521 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1413 | 0.186 | 1.72 / 43.7 | element 1 |
| 2 | 5.5682 | 0.006 | air |  |
| 3 | 1.2587 | 0.0698 | 1.72 / 50.3 | element 2 |
| 4 | 0.5311 | 0.232 | air |  |
| 5 | 2.4881 | 0.0651 | 1.757 / 47.9 | element 3 |
| 6 | 0.6393 | 0.0977 | air |  |
| 7 | 4.2587 | 0.3636 | 1.61659 / 36.6 | element 4 |
| 8 | -7.5941 | 0.0047 | air |  |
| 9 | 1.0986 | 0.0651 | 1.67 / 57.3 | element 5 |
| 10 | 0.6588 | 0.4655 | 1.5927 / 35.5 | element 6 |
| 11 | -1.6073 | 0.1042 | air |  |
| 12 | -6.3013 | 0.1753 | 1.757 / 47.9 | element 7 |
| 13 | -0.8649 | 0.0698 | 1.80518 / 25.4 | element 8 |
| 14 | 1.84 | 0.1046 | air |  |
| 15 | -3.0518 | 0.1395 | 1.6968 / 55.6 | element 9 |
| 16 | -0.957 | 0.0093 | air |  |
| 17 | 11.4357 | 0.1395 | 1.6968 / 55.6 | element 10 |
| 18 | -1.5778 | 1.7557 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.7557 | mm | 0.006 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the radii of surfaces 15 and 16 have lost their minus signs. Focal length and
  image distance then agree to four digits.
- The field angle of 92 degrees stands in the text for all embodiments.
- Stop: the text says that it is between the thick cemented doublet (elements 5 and 6) and the
  negative cemented doublet behind it. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
