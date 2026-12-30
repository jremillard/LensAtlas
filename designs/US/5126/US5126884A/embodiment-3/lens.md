# Zoom lens, 11 elements, 28.8018 to 48.5048 mm

- lens: US5126884A/embodiment-3
- source: US5126884A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8018 to 48.5048
- half_field_deg: 36.3 to 23.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 28.8018 to 48.5048 mm, with a half field of 36.3
to 23.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d14 | d20 |
|---|---|---|---|---|
| 1 | 28.8018 | 36.3 | 8.7904 | 7.4019 |
| 2 | 35.0025 | not given | 6.4676 | 13.5812 |
| 3 | 48.5048 | 23.9 | 3.4642 | 27.037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.78 | 1 | 1.7481 / 52.3 | element 1 |
| 2 | 11.27 | 2.6 | air |  |
| 3 | 13.256 | 5 | 1.54739 / 53.5 | element 2 |
| 4 | -140.173 | 2.1 | air |  |
| 5 | -17.493 | 3.4 | 1.67025 / 57.5 | element 3 |
| 6 | -25.499 | 1 | air |  |
| 7 | -143.198 | 0.9 | 1.77279 / 49.4 | element 4 |
| 8 | 10.344 | 5.6 | 1.56384 / 60.7 | element 5 |
| 9 | -40.288 | 0.1 | air |  |
| 10 | 26.584 | 4.3 | 1.48749 / 70.4 | element 6 |
| 11 | -10.323 | 1.5 | 1.86994 / 39.8 | element 7 |
| 12 | -14.227 | 0.55 | air |  |
| 13 | -120 | 1.5 | 1.49782 / 82.6 | element 8 |
| 14 | -36.074 | d14 | air |  |
| 15 | -31.85 | 3.1 | 1.6968 / 55.6 | element 9 |
| 16 | -14.8 | 1.9 | air |  |
| 17 | -13.005 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -64.157 | 4.5 | air |  |
| 19 | -13.605 | 1.3 | 1.62041 / 60.1 | element 11 |
| 20 | -100.951 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8018 | mm | 0.115 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.4019 | mm | 0.1728108 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35.0025 | mm | 0.14 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.5812 | mm | 0.210015 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.5048 | mm | 0.194 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 27.037 | mm | 0.2910288 | printed | Embodiment 3 in text.md |
| f_g1 | focal length, surfaces 1 to 14 |  | 19.47 | mm | 0.0779 | printed | lens table of Embodiment 3 in text.md |
| f_g2 | focal length, surfaces 15 to 20 |  | -19.38 | mm | 0.0775 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the thickness of surface 17 is 1.3, the patent
  text has 1.90. With this number the printed focal lengths, back focuses and the focal lengths of
  both groups follow.
- Stop: the text puts it between surfaces 12 and 13, but does not print the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
