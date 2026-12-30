# Endoscope objective, 5 elements, f/4.358

- lens: US8715170B2/example-3
- source: US8715170B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.636
- f_number: 4.358
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective optical system
for endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.636 mm at
f/4.358, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 33.1 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4552 | 1.697 / 48.52 | element 1 |
| 2 | 1.0564 | 0.1567 | air |  |
| 3 | 2.61 | 1.2495 | 1.7725 / 49.6 | element 2 |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.3 | 1.52134 / 74.98 | stop |
| 6 | infinity | 0.11 | air |  |
| 7 | -11.3116 | 1.3143 | 1.883 / 40.76 | element 3 |
| 8 | -2.1141 | 0.1 | air |  |
| 9 | 5.6113 | 0.8 | 1.72916 / 54.68 | element 4 |
| 10 | -1.8594 | 0.0802 | 1.92286 / 18.9 | element 5 |
| 11 | -5.4306 | 1.6955 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.02 | 1.51 / 64.05 |  |
| 14 | infinity | 0.7 | 1.61062 / 50.49 |  |
| 15 | infinity | 0.0302 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.636 | mm | 0.00654 | printed | Table 19 in text.md |
| bf | image distance from the last surface, object at the printed distance |  | 0.0302 | mm | 0.033 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 19 gives the focal length, the F-number, the angle of view of 77.00 degrees and the image
  height of 1.056 mm.
- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
