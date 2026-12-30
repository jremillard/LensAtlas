# Endoscope objective, 7 elements, 1 mm, f/7.03

- lens: US5424877A/embodiment-23
- source: US5424877A
- example: Embodiment 23, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.03
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/7.03.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 16.7504 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8375.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2094 | 1.7682 / 71.79 | element 1 |
| 2 | 4.3559 | 0.201 | air |  |
| 3 | infinity | 0.1675 | 1.788 / 47.43 | element 2 |
| 4 | 0.5268 | 0.2513 | air |  |
| 5 | infinity | 1.5662 | 1.788 / 47.43 |  |
| 6 | infinity | 2.5159 | 1.788 / 47.38 | element 3, stop |
| 7 | -1.9079 | 0.0838 | air |  |
| 8 | 3.4045 | 1.1725 | 1.64 / 60.09 | element 4 |
| 9 | -1.5067 | 0.4188 | 1.84666 / 23.88 | element 5 |
| 10 | -6.3149 | 0.9715 | air |  |
| 11 | -2.1935 | 1.9598 | 1.72825 / 28.46 | element 6 |
| 12 | infinity | 1.0218 | 1.7725 / 49.66 | element 7 |
| 13 | -3.2295 | 1.6885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
