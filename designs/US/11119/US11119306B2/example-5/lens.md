# Endoscope objective, 6 elements, 2.39 mm, f/2.354

- lens: US11119306B2/example-5
- source: US11119306B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.39
- f_number: 2.354
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Image pickup optical system,
endoscope, and image pickup apparatus". It has 6 elements with spherical surfaces only. The focal
length is 2.39 mm at f/2.354.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 0.6 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.27.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.51825 / 63.93 |  |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 1.68 | 1.55098 / 45.49 |  |
| 4 | infinity | 0.7 | air |  |
| 5 | infinity | 0.65 | 1.88815 / 40.52 | element 1 |
| 6 | -5.47 | 0.08 | air |  |
| 7 | 7.242 | 1.3 | 1.59143 / 60.88 | element 2 |
| 8 | -2.526 | 0.5 | 1.85504 / 23.59 | element 3 |
| 9 | -11.281 | 0.18 | air |  |
| 10 | 7.543 | 3.06 | 1.73234 / 54.45 | element 4 |
| 11 | -7.543 | 0.65 | air |  |
| 12 | infinity | 0.03 | air | stop |
| 13 | infinity | 0.3 | 1.523 / 66.3 |  |
| 14 | infinity | 0.56 | air |  |
| 15 | 3.853 | 1.9 | 1.88815 / 40.52 | element 5 |
| 16 | infinity | 0.13 | air |  |
| 17 | -2.762 | 0.5 | 1.88815 / 40.52 | element 6 |
| 18 | infinity | 0.73 | air |  |
| 19 | infinity | 0.45 | 1.51825 / 63.93 |  |
| 20 | infinity | 0.4 | 1.51825 / 63.93 |  |
| 21 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39 | mm | 0.00956 | printed | lens table of Example 5 in text.md |
| m | lateral magnification |  | -1.18 |  | 0.005 | printed | table of Examples 4 and 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an object distance of 0.6 mm and a magnification of -1.18. The calculated
  magnification is -1.180, and the image lies 0.018 mm behind surface 21, the image sensor.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
