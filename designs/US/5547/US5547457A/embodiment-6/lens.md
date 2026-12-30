# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/embodiment-6
- source: US5547457A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 45.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 30.54 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.403 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3724 | 1.883 / 40.78 | element 1 |
| 2 | 2.1726 | 3.2464 | air |  |
| 3 | 2.2346 | 0.4655 | 1.51633 / 64.15 | element 2 |
| 4 | infinity | 0.0186 | air |  |
| 5 | infinity | 0.4221 | air | stop |
| 6 | infinity | 0.3724 | 1.883 / 40.78 | element 3 |
| 7 | 8.7232 | 0.54 | air |  |
| 8 | infinity | 0.2483 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.1241 | air |  |
| 10 | infinity | 0.6518 | 1.51633 / 64.15 | element 4 |
| 11 | -2.6071 | 0.2173 | air |  |
| 12 | 2.1837 | 1.5518 | 1.72916 / 54.68 | element 5 |
| 13 | -1.9056 | 0.3228 | 1.84666 / 23.78 | element 6 |
| 14 | 25.4836 | 0.5338 | air |  |
| 15 | infinity | 0.7697 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.046 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.046 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 45.403 deg | 0.7045 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
