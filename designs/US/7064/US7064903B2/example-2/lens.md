# Zoom lens, 20 elements, 1 to 12.6 mm, f/1.85

- lens: US7064903B2/example-2
- source: US7064903B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.6
- f_number: 1.85
- half_field_deg: 33.05
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens device and shooting system". It has 20
elements with spherical surfaces only. The focal length is 1 to 12.6 mm at f/1.85, with a half field
of 33.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.05 | 0.01 | 4.95 | 0.22 | 0.575229 |
| 2 | 3.25 | not given | not given | 3.11 | 1.41 | 0.65 | 0.589581 |
| 3 | 12.6 | not given | not given | 4.86 | 0.16 | 0.15 | 0.574417 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.805 | 0.24 | 1.76859 / 26.5 | element 1 |
| 2 | 9.4 | 1.22 | 1.48915 / 70.2 | element 2 |
| 3 | -46.355 | 0.69 | air |  |
| 4 | 11.809 | 0.94 | 1.62287 / 60.3 | element 3 |
| 5 | -46.632 | 0.02 | air |  |
| 6 | 5.792 | 0.71 | 1.65425 / 58.5 | element 4 |
| 7 | 13.718 | d7 | air |  |
| 8 | 12.305 | 0.11 | 1.88814 / 40.8 | element 5 |
| 9 | 2.16 | 0.36 | air |  |
| 10 | 12.728 | 0.09 | 1.80811 / 46.6 | element 6 |
| 11 | 4.616 | 0.49 | air |  |
| 12 | -2.008 | 0.09 | 1.77621 / 49.6 | element 7 |
| 13 | 5.476 | 0.34 | 1.93306 / 21.3 | element 8 |
| 14 | -5.07 | d14 | air |  |
| 15 | -2.817 | 0.1 | 1.77621 / 49.6 | element 9 |
| 16 | 3.149 | 0.4 | 1.81265 / 25.4 | element 10 |
| 17 | -84.53 | d17 | air |  |
| 18 | infinity | 0.3 | air | stop |
| 19 | -15.978 | 0.33 | 1.60718 / 38 | element 11 |
| 20 | -3.874 | 0.02 | air |  |
| 21 | 7.271 | 0.13 | 1.88815 / 40.8 | element 12 |
| 22 | 3.922 | 0.61 | 1.48915 / 70.2 | element 13 |
| 23 | -7.297 | 0.04 | air |  |
| 24 | 6.591 | 0.74 | 1.48915 / 70.2 | element 14 |
| 25 | -2.556 | 0.13 | 1.88815 / 40.8 | element 15 |
| 26 | 44.549 | 0.03 | air |  |
| 27 | 8.397 | 0.6 | 1.57047 / 42.8 | element 16 |
| 28 | -3.868 | 2.76 | air |  |
| 29 | 27.097 | 0.11 | 1.85482 / 23.9 | element 17 |
| 30 | 4.091 | 0.38 | air |  |
| 31 | -10.246 | 0.31 | 1.48915 / 70.2 | element 18 |
| 32 | -4.059 | 0.02 | air |  |
| 33 | 3.677 | 0.45 | 1.48915 / 70.2 | element 19 |
| 34 | -11.096 | 0.18 | air |  |
| 35 | 4.62 | 0.2 | 1.51825 / 64.1 | element 20 |
| 36 | 9.914 | 0.54 | air |  |
| 37 | infinity | 3.23 | 1.60718 / 38 |  |
| 38 | infinity | 1.74 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 3.25 | mm | 0.013 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.76859 / 26.5 is the glass with 1.76182
  at the d line.
- The patent prints the full fields 66.1, 5.4 and 1.94 degrees and the focal lengths 1, 3.25 and
  12.6. The fields 5.4 and 1.94 do not belong to these focal lengths: with the image height of the
  first position they fit about 13 and 36. They were left out.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 12.6591). The
  patent means something else, or the number was misread.
