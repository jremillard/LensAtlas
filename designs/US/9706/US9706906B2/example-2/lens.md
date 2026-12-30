# Endoscope objective, 9 elements, 0.716 mm, f/3

- lens: US9706906B2/example-2
- source: US9706906B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 3
- half_field_deg: 30
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 9 elements with spherical surfaces only. The focal length is 0.716 mm at f/3, with a half
field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 16.
- Entrance pupil diameter 0.2385.
- Half field: 29.998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.95702 | 1.5 | 1.883 / 40.7645 | element 1 |
| 2 | 2.98074 | 0.689341 | air |  |
| 3 | -11.5723 | 1.7935 | 1.76182 / 26.5174 | element 2 |
| 4 | -2.83423 | 0.288 | air |  |
| 5 | -2.74912 | 1.7935 | 1.63854 / 55.3792 | element 3 |
| 6 | 11.0428 | 0.514887 | air |  |
| 7 | 10.0787 | 1.70439 | 1.84666 / 23.7775 | element 4 |
| 8 | 7.26287 | 1.75569 | 1.7495 / 35.3319 | element 5 |
| 9 | 4.59815 | 0.214991 | air |  |
| 10 | 5.33836 | 2.01427 | 1.603 / 65.4427 | element 6 |
| 11 | -4.52516 | 0.392832 | air |  |
| 12 | -1.47378 | 1.04509 | 1.54072 / 47.2264 | element 7 |
| 13 | -2 | 0.209019 | air |  |
| 14 | 2.70984 | 0.895795 | 1.92286 / 18.8966 | element 8 |
| 15 | 1.49409 | 0.298598 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 2.19475 | 0.82944 | 1.62041 / 60.2887 | element 9 |
| 18 | -2.97994 | 3.68799 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.252018037 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.65818). The
  patent means something else, or the number was misread.
- Focal length: 0.7155 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 3.
