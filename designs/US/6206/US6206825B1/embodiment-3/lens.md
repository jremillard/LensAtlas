# Endoscope objective, 5 elements, 0.817 mm

- lens: US6206825B1/embodiment-3
- source: US6206825B1
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.817
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination system for
endoscopes and an endoscope having the illumination system". It has 5 elements with spherical
surfaces only. The focal length is 0.817 mm, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0886 | 1.51633 / 64.15 | element 1 |
| 2 | 0.4836 | 0.2039 | air |  |
| 3 | 0.8595 | 0.2127 | 1.78472 / 25.71 | element 2 |
| 4 | infinity | 0.1817 | air | stop |
| 5 | infinity | 0.0886 | 1.51633 / 64.15 |  |
| 6 | infinity | 0.0443 | air |  |
| 7 | -2.185 | 0.0665 | 1.78472 / 25.71 | element 3 |
| 8 | 0.5047 | 0.3434 | 1.6968 / 55.53 | element 4 |
| 9 | -0.8824 | 0.2437 | air |  |
| 10 | 1.163 | 0.926 | 1.72916 / 54.68 | element 5 |
| 11 | infinity | 0.1772 | 1.54814 / 45.78 |  |
| 12 | infinity | 0.3545 | 1.514 / 75 |  |
| 13 | infinity | 0.1661 | 1.497 / 81.61 |  |
| 14 | infinity | 0.041 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.817 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.594 | mm | 0.00638 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.62917). The
  patent means something else, or the number was misread.
