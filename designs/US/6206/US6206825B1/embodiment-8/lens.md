# Endoscope objective, 5 elements, 0.825 mm

- lens: US6206825B1/embodiment-8
- source: US6206825B1
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.825
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination system for
endoscopes and an endoscope having the illumination system". It has 5 elements with spherical
surfaces only. The focal length is 0.825 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0916 | 1.51633 / 64.15 | element 1 |
| 2 | 0.4946 | 0.2108 | air |  |
| 3 | 0.9964 | 0.2199 | 1.78472 / 25.71 | element 2 |
| 4 | infinity | 0.1983 | air | stop |
| 5 | infinity | 0.0916 | 1.51633 / 64.15 |  |
| 6 | infinity | 0.0458 | air |  |
| 7 | -3.2009 | 0.0687 | 1.78472 / 25.71 | element 3 |
| 8 | 0.5537 | 0.3551 | 1.6968 / 55.53 | element 4 |
| 9 | -0.9075 | 0.2978 | air |  |
| 10 | 1.2448 | 0.9576 | 1.72916 / 54.68 | element 5 |
| 11 | infinity | 0.1833 | 1.54814 / 45.78 |  |
| 12 | infinity | 0.3666 | 1.514 / 75 |  |
| 13 | infinity | 0.1718 | 1.497 / 81.61 |  |
| 14 | infinity | 0.0424 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.825 | mm | 0.006 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.707 | mm | 0.00683 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.68364). The
  patent means something else, or the number was misread.
