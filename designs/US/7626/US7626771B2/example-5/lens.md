# Telephoto lens, 13 elements, 780 mm, f/5.8

- lens: US7626771B2/example-5
- source: US7626771B2
- example: Example 5, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 780
- f_number: 5.8
- half_field_deg: 1.59
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 13 elements with spherical surfaces only. The focal length is 780 mm at
f/5.8, with a half field of 1.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.59 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | 236.92597 | 19.5 | 1.43387 / 95.1 | element 1 |
| 4 | -469.15176 | 36.59 | air |  |
| 5 | 134.37383 | 15.67 | 1.43387 / 95.1 | element 2 |
| 6 | 5816.64898 | 2.17 | air |  |
| 7 | -817.64426 | 5.9 | 1.72916 / 54.7 | element 3 |
| 8 | 253.37464 | 47.29 | air |  |
| 9 | 79.58893 | 12.15 | 1.497 / 81.5 | element 4 |
| 10 | 224.55858 | 1.23 | air |  |
| 11 | 94.47835 | 5.5 | 1.734 / 51.5 | element 5 |
| 12 | 60.32167 | 98.06 | air |  |
| 13 | 482.85167 | 3.03 | 1.76182 / 26.5 | element 6 |
| 14 | -153.68009 | 2 | 1.883 / 40.8 | element 7 |
| 15 | 114.10052 | 50.39 | air |  |
| 16 | infinity | 15.92 | air | stop |
| 17 | 63.09136 | 3.55 | 1.51633 / 64.1 | element 8 |
| 18 | -174.78037 | 2.15 | air |  |
| 19 | 207.07427 | 2.66 | 1.58267 / 46.4 | element 9 |
| 20 | -88.48685 | 1.3 | 1.744 / 44.8 | element 10 |
| 21 | 47.49499 | 51.32 | air |  |
| 22 | 312.85056 | 7.58 | 1.74077 / 27.8 | element 11 |
| 23 | -40.24751 | 0.1 | 1.63555 / 22.7 | element 12 |
| 24 | -57.16762 | 2 | 1.762 / 40.1 | element 13 |
| 25 | -1193.63059 | 10 | air |  |
| 26 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 27 | infinity | 75.00421 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 780 | mm | 3.12 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 100.92 | mm | 0.404 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 87.2042). The
  patent means something else, or the number was misread.
