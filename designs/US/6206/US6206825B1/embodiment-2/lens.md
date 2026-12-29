# Endoscope objective, 6 elements, 0.794 mm

- lens: US6206825B1/embodiment-2
- source: US6206825B1
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.794
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination system for
endoscopes and an endoscope having the illumination system". It has 6 elements with spherical
surfaces only. The focal length is 0.794 mm, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0886 | 1.51633 / 64.15 | element 1 |
| 2 | 0.3932 | 0.1329 | air |  |
| 3 | 3.4298 | 0.0665 | 1.51633 / 64.15 | element 2 |
| 4 | 0.4338 | 0.4209 | 1.883 / 40.78 | element 3 |
| 5 | -7.9322 | 0.0066 | air |  |
| 6 | infinity | 0.0886 | 1.883 / 40.78 | stop |
| 7 | infinity | 0.0576 | air |  |
| 8 | infinity | 0.0886 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.0443 | air |  |
| 10 | -2.185 | 0.0665 | 1.78472 / 25.71 | element 4 |
| 11 | 0.5047 | 0.3434 | 1.6968 / 55.53 | element 5 |
| 12 | -0.8824 | 0.2437 | air |  |
| 13 | 1.163 | 0.926 | 1.72916 / 54.68 | element 6 |
| 14 | infinity | 0.1772 | 1.54814 / 45.78 |  |
| 15 | infinity | 0.3545 | 1.514 / 75 |  |
| 16 | infinity | 0.1661 | 1.497 / 81.61 |  |
| 17 | infinity | 0.041 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.794 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.594 | mm | 0.00638 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.63551). The
  patent means something else, or the number was misread.
