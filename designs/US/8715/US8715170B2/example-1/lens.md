# Endoscope objective, 5 elements, f/4.350

- lens: US8715170B2/example-1
- source: US8715170B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.516
- f_number: 4.350
- half_field_deg: 41.64
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective optical system
for endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.516 mm at
f/4.350, with a half field of 41.64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 36 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.03 | air |  |
| 3 | infinity | 0.3 | 1.51742 / 52.43 | element 1 |
| 4 | 0.977 | 0.36 | air |  |
| 5 | 3.301 | 0.65 | 1.883 / 40.76 | element 2 |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.3 | 1.52113 / 66.5 | stop |
| 8 | infinity | 0.12 | air |  |
| 9 | -2.744 | 0.93 | 1.883 / 40.76 | element 3 |
| 10 | -1.462 | 0.08 | air |  |
| 11 | 4.021 | 1.24 | 1.72916 / 54.68 | element 4 |
| 12 | -1.686 | 0.3 | 1.92286 / 18.9 | element 5 |
| 13 | -7.128 | 0.895 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.02 | 1.51 / 64.05 |  |
| 16 | infinity | 0.7 | 1.61062 / 50.49 |  |
| 17 | infinity | 0.0214 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.516 | mm | 0.00606 | printed | Table 19 in text.md |
| bf | image distance from the last surface, object at the printed distance |  | 0.0214 | mm | 0.03 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 19 gives the focal length, the F-number, the angle of view of 83.28 degrees and the image
  height of 1.056 mm.
- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
