# Endoscope objective, 7 elements, 1 mm, f/6.98

- lens: US5424877A/embodiment-31
- source: US5424877A
- example: Embodiment 31, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/6.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 19.1022 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.9551.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2388 | 1.7682 / 71.79 | element 1 |
| 2 | 3.945 | 0.2292 | air |  |
| 3 | infinity | 0.191 | 1.788 / 47.43 | element 2 |
| 4 | 0.7274 | 0.2865 | air |  |
| 5 | infinity | 1.7849 | 1.788 / 47.43 |  |
| 6 | infinity | 2.8693 | 1.788 / 47.38 | element 3, stop |
| 7 | -2.1274 | 0.0949 | air |  |
| 8 | 13.2749 | 1.3362 | 1.62041 / 60.27 | element 4 |
| 9 | -1.6254 | 0.4767 | 1.84666 / 23.88 | element 5 |
| 10 | -6.6415 | 1.106 | air |  |
| 11 | 12.108 | 2.234 | 1.72825 / 28.46 | element 6 |
| 12 | infinity | 1.1643 | 1.7725 / 49.66 | element 7 |
| 13 | -11.7235 | 1.89447 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
