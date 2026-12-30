# Endoscope objective, 4 elements, 1 mm, f/3.58

- lens: US9775494B2/example-4
- source: US9775494B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.58
- half_field_deg: 44.04
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical
system and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/3.58, with a half field of 44.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.041 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5574 | 1.883 / 40.76 | element 1 |
| 2 | 1.4786 | 0.8083 | air |  |
| 3 | infinity | 0.5574 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.0557 | air |  |
| 5 | infinity | 3.229 | 1.883 / 40.76 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.2508 | air | stop |
| 8 | 3.4826 | 1.3936 | 1.72916 / 54.68 | element 2 |
| 9 | -3.4826 | 0.1394 | air |  |
| 10 | infinity | 0.432 | 1.51401 / 75.26 |  |
| 11 | infinity | 0.1394 | air |  |
| 12 | 2.6785 | 1.2542 | 1.51633 / 64.15 | element 3 |
| 13 | -1.6389 | 0.3763 | 1.92286 / 18.9 | element 4 |
| 14 | -4.6881 | 0.7878 | air |  |
| 15 | infinity | 0.5574 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.0139 | 1.513 / 53 |  |
| 17 | infinity | 0.5574 | 1.5051 / 63.26 |  |
| 18 | infinity | -0.041277 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent puts the image on surface 18. That is for a near object, whose distance is not printed.
  For an object at infinity the paraxial focus lies a little in front of it.
