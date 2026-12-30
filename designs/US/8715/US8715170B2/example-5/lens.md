# Endoscope objective, 5 elements, f/4.342

- lens: US8715170B2/example-5
- source: US8715170B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.526
- f_number: 4.342
- half_field_deg: 41.805
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective optical system
for endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.526 mm at
f/4.342, with a half field of 41.805 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 33.1 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.805 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.6779 / 55.34 | element 1 |
| 2 | 0.9723 | 0.1982 | air |  |
| 3 | 4.3326 | 1.4407 | 1.883 / 40.76 | element 2 |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.3 | 1.52134 / 74.98 | stop |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 1.2264 | 1.883 / 40.76 | element 3 |
| 8 | -1.9443 | 0.7738 | air |  |
| 9 | 3.6443 | 1 | 1.72916 / 54.68 | element 4 |
| 10 | -1.9195 | 1.9553 | 1.92286 / 18.9 | element 5 |
| 11 | -10.9655 | 0.13 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.02 | 1.51 / 64.05 |  |
| 14 | infinity | 0.7 | 1.61062 / 50.49 |  |
| 15 | infinity | 0.0261 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.526 | mm | 0.0061 | printed | Table 19 in text.md |
| bf | image distance from the last surface, object at the printed distance |  | 0.0261 | mm | 0.031 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 19 gives the focal length, the F-number, the angle of view of 83.61 degrees and the image
  height of 1.056 mm.
- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
