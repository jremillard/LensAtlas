# Endoscope objective, 9 elements, 0.805 mm, f/4

- lens: US9706906B2/example-1
- source: US9706906B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 4
- half_field_deg: 29.97
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 9 elements with spherical surfaces only. The focal length is 0.805 mm at f/4, with a half
field of 29.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 14.
- Entrance pupil diameter 0.2013.
- Half field: 29.9717 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.80837 | 1.5 | 1.883 / 40.7645 | element 1 |
| 2 | 4.14645 | 0.400822 | air |  |
| 3 | -9.69475 | 1.50498 | 1.76182 / 26.5174 | element 2 |
| 4 | -2.85208 | 0.288 | air |  |
| 5 | -3.27565 | 1.50498 | 1.63854 / 55.3792 | element 3 |
| 6 | 6.22293 | 0.226368 | air |  |
| 7 | 6.83208 | 1.41587 | 1.84666 / 23.7775 | element 4 |
| 8 | 6.75522 | 1.46717 | 1.7495 / 35.3319 | element 5 |
| 9 | 3.18333 | 0.214991 | air |  |
| 10 | 3.73937 | 1.72575 | 1.603 / 65.4427 | element 6 |
| 11 | -3.71946 | 0.392832 | air |  |
| 12 | -1.7681 | 1.04509 | 1.54072 / 47.2264 | element 7 |
| 13 | -2.48904 | 0.209019 | air |  |
| 14 | infinity | 0.298598 | air | stop |
| 15 | 2.5571 | 0.895795 | 1.92286 / 18.8966 | element 8 |
| 16 | 1.45226 | 0.298598 | air |  |
| 17 | 1.98468 | 0.82944 | 1.62041 / 60.2887 | element 9 |
| 18 | -3.11608 | 3.503161 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 3.50316 | mm | 0.016 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 0.8051 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 4.
