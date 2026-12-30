# Endoscope objective, 9 elements, 1.075 to 1.318 mm, f/3.45 to 3.75

- lens: US10996455B2/example-4
- source: US10996455B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.075 to 1.318
- f_number: 3.45 to 3.75
- half_field_deg: 79.85
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus, and endoscope". It has 9 elements with spherical surfaces only. The focal length
is 1.075 to 1.318 mm at f/3.45 to 3.75, with a half field of 79.85 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d10 | d12 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.075 | 3.454 | 79.85 | 0.772 | 0.1884 | 0.4165 | 0.6307 | -0.042522 |
| 2 | 1.318 | 3.752 | not given | 0.0706 | 0.8898 | 0.7444 | 0.3028 | -0.439449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815 / 40.76 | element 1 |
| 2 | 1.3137 | 1.054 | air |  |
| 3 | 153.3896 | 0.797 | 1.51825 / 64.14 | element 2 |
| 4 | -3.5841 | 0.38 | air |  |
| 5 | -2.2715 | 0.542 | 1.72733 / 29.23 | element 3 |
| 6 | 7.377 | 0.752 | 1.77621 / 49.6 | element 4 |
| 7 | -2.6647 | d7 | air |  |
| 8 | 2.832 | 0.718 | 1.59667 / 35.31 | element 5 |
| 9 | -19.9623 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -6.107 | 0.903 | 1.70442 / 30.13 | element 6 |
| 12 | 4.5555 | d12 | air |  |
| 13 | 3.8753 | 0.766 | 1.77621 / 49.6 | element 7 |
| 14 | -46.7115 | 0.032 | air |  |
| 15 | 2.6535 | 1.325 | 1.69979 / 55.53 | element 8 |
| 16 | -2.8117 | 0.478 | 1.97189 / 17.47 | element 9 |
| 17 | -38.5243 | 0.162 | air |  |
| 18 | infinity | 0.32 | 1.51825 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.48 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.4 | 1.51825 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.075 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 79.85 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.318 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 0.675694). The
  patent means something else, or the number was misread.
