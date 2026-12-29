# Zoom lens, 8 elements, 31.23 to 153 mm, f/4.6 to 13.15

- lens: US6091901A/example-13
- source: US6091901A
- example: Example 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.23 to 153
- f_number: 4.6 to 13.15
- half_field_deg: 28.9 to 6.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.23 to 153 mm at f/4.6 to 13.15, with a half field of 28.9 to 6.45 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 31.23 | 4.6 | 28.9 | 1.75 | 3 | 16.37 | 5.956829 |
| 2 | 153 | 13.15 | 6.45 | 33.52 | 16.63 | 2 | 66.242762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 429.85 | 1.2 | 1.65856 / 32 | element 1 |
| 2 | 21.446 | 0.59 | air |  |
| 3 | 22.077 | 4.39 | 1.62056 / 59.1 | element 2 |
| 4 | -166.599 | d4 | air |  |
| 5 | -80.714 | 1 | 1.87648 / 41.2 | element 3 |
| 6 | 27.313 | 2.33 | 1.847 / 23.8 | element 4 |
| 7 | 502.78 | 0.2 | air |  |
| 8 | 20.107 | 2.09 | 1.70913 / 50.4 | element 5 |
| 9 | 288.922 | 0.55 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -39.838 | 1 | 1.85695 / 27.2 | element 6, asphere |
| 12 | 57.388 | 2.36 | air |  |
| 13 | 68.729 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.69 | d14 | air | asphere |
| 15 | -13.837 | 1.75 | 1.697 / 55.5 | element 8 |
| 16 | 141.88 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 10.432 | -1.2751E-04 | -1.969E-06 | 6.2238E-08 | -1.8774E-09 |
| 14 | 0 | 4.3482E-05 | 9.5367E-08 | -2.0319E-09 | 9.6226E-11 |
| 16 | 0 | -5.6714E-05 | 1.5549E-07 | -5.7381E-10 | 6.3284E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.23 | mm | 0.125 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 153 | mm | 0.612 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
