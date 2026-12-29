# Endoscope objective, 5 elements, 0.727 mm

- lens: US6206825B1/embodiment-7
- source: US6206825B1
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.727
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination system for
endoscopes and an endoscope having the illumination system". It has 5 elements with spherical
surfaces only. The focal length is 0.727 mm, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | 1.51633 / 64.15 | element 1 |
| 2 | 0.44 | 0.2239 | air |  |
| 3 | 0.5969 | 0.199 | 1.78472 / 25.71 | element 2 |
| 4 | infinity | 0.0155 | air | stop |
| 5 | infinity | 0.08 | 1.51633 / 64.15 |  |
| 6 | infinity | 0.04 | air |  |
| 7 | -0.7168 | 0.06 | 1.78472 / 25.71 | element 3 |
| 8 | 0.2927 | 0.2882 | 1.6968 / 55.53 | element 4 |
| 9 | -0.5898 | 0.3002 | air |  |
| 10 | 1.0095 | 0.8185 | 1.72916 / 54.68 | element 5 |
| 11 | infinity | 0.1601 | 1.54814 / 45.78 |  |
| 12 | infinity | 0.3202 | 1.514 / 75 |  |
| 13 | infinity | 0.1501 | 1.497 / 81.61 |  |
| 14 | infinity | 0.037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.727 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.01 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.891551). The
  patent means something else, or the number was misread.
