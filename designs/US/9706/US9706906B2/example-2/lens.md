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
It has 9 elements with spherical surfaces only. The focal length is not given mm at f/3, with a half
field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- A coordinate break moves the axes for everything after it by the decenters.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 17.
- Entrance pupil diameter 0.2385.
- Half field: 29.998 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -6.95702 | 1.5 | 1.883 / 40.7645 | element 1 |
| 2 | sphere | 2.98074 | 0.689341 | air |  |
| 3 | sphere | -11.5723 | 1.7935 | 1.76182 / 26.5174 | element 2 |
| 4 | sphere | -2.83423 | 0.288 | air |  |
| 5 | sphere | -2.74912 | 1.7935 | 1.63854 / 55.3792 | element 3 |
| 6 | sphere | 11.0428 | 0.514887 | air |  |
| 7 | sphere | 10.0787 | 1.70439 | 1.84666 / 23.7775 | element 4 |
| 8 | sphere | 7.26287 | 1.75569 | 1.7495 / 35.3319 | element 5 |
| 9 | sphere | 4.59815 | 0.214991 | air |  |
| 10 | sphere | 5.33836 | 2.01427 | 1.603 / 65.4427 | element 6 |
| 11 | sphere | -4.52516 | 0.392832 | air |  |
| 12 | coordinate break |  | 0 |  | to the axis of one of the two rear groups |
| 13 | sphere | -1.47378 | 1.04509 | 1.54072 / 47.2264 | element 7 |
| 14 | sphere | -2 | 0.209019 | air |  |
| 15 | sphere | 2.70984 | 0.895795 | 1.92286 / 18.8966 | element 8 |
| 16 | sphere | 1.49409 | 0.298598 | air |  |
| 17 | sphere | infinity | 0.1 | air | stop |
| 18 | sphere | 2.19475 | 0.82944 | 1.62041 / 60.2887 | element 9 |
| 19 | sphere | -2.97994 | 3.68799 | air |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 0.72 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from surface 19 along the axis of the rear group, object at the printed distance |  | 3.68799 | mm | 0.006 | printed | distance fb of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is a stereo pair: behind the common front (elements 1 to 6) stand two equal rear
  groups side by side, each with its own stop and picture. The table gives one of them; its axis is
  0.72 mm beside the axis of the front (table of values in text.md). With this shift the picture is
  sharp (about 1 um) from -30 to +30 degrees; without it rays are lost.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 0.7155 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 3.
