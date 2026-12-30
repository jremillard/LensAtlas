# Zoom lens, 17 elements, 18.7 to 188 mm, f/3.55 to 6.91

- lens: US9519155B2/example-6
- source: US9519155B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.7 to 188
- f_number: 3.55 to 6.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus and method for
manufacturing the optical system". It has 17 elements and 2 aspheric surfaces. The focal length is
18.7 to 188 mm at f/3.55 to 6.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.7 | 3.55 | not given | 1 | 23.9 | 0.9 | 1.8 | 38.651766 |
| 2 | 70 | 5.39 | not given | 36 | 8.3 | 0.9 | 1.8 | 72.235794 |
| 3 | 188 | 6.91 | not given | 57.3 | 1 | 1.9 | 2.3 | 96.829775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.3686 | 1.4 | 1.834 / 37.18 | element 1 |
| 2 | 51.2341 | 9.8 | 1.49782 / 82.57 | element 2 |
| 3 | 588.9823 | 0.12 | air |  |
| 4 | 65.0932 | 6.4 | 1.49782 / 82.57 | element 3 |
| 5 | -3559.641 | d5 | air |  |
| 6 | 37.4711 | 1.2 | 1.77377 / 47.25 | element 4, asphere |
| 7 | 10.8979 | 6.4 | air |  |
| 8 | -29.5092 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 58.339 | 0.15 | air |  |
| 10 | 26.3202 | 4.22 | 1.84666 / 23.8 | element 6 |
| 11 | -34.7037 | 1.05 | air |  |
| 12 | -18.68 | 1 | 1.804 / 46.6 | element 7 |
| 13 | -67.5427 | d13 | air |  |
| 14 | infinity | 1.63 | air | stop |
| 15 | 23.9912 | 3.18 | 1.49782 / 82.57 | element 8 |
| 16 | -62.5375 | 0.12 | air |  |
| 17 | 33.2119 | 4.26 | 1.49782 / 82.57 | element 9 |
| 18 | -21.0524 | 0.9 | 1.80518 / 25.45 | element 10 |
| 19 | -74.247 | d19 | air |  |
| 20 | 358.8111 | 0.8 | 1.741 / 52.77 | element 11 |
| 21 | 18.2134 | 2.5 | 1.80518 / 25.45 | element 12 |
| 22 | 45.8626 | 2 | air |  |
| 23 | -50 | 0.8 | 1.72916 / 54.61 | element 13 |
| 24 | -254.5612 | 1.2 | air |  |
| 25 | -248.365 | 1.9 | 1.603 / 65.44 | element 14 |
| 26 | -49.5474 | d26 | air |  |
| 27 | -30 | 4 | 1.49697 / 82.47 | element 15 |
| 28 | -20.4714 | 0.08 | air | asphere |
| 29 | 43.8397 | 4.25 | 1.48749 / 70.31 | element 16 |
| 30 | -31.5343 | 1.4 | air |  |
| 31 | -16.1983 | 1.63 | 1.834 / 37.18 | element 17 |
| 32 | -30.099 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -31.2672 | 7.83E-05 | -5.54E-07 | 3.32E-09 | -1.18E-11 | 1.88E-14 |
| 28 | -5.9613 | -9.15E-05 | 3.67E-07 | -3.27E-09 | 1.76E-11 | -6.39E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.0748 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 188 | mm | 0.752 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 187.216). The
  patent means something else, or the number was misread.
- Space 5 of position 3 is printed as 56.8, the same number as in example 5. With it the focal
  length is 187.2 mm instead of 188 and the back focus 98.5 instead of 96.6 mm, and the spaces do
  not add up to the printed total length of 222.5 mm. With 57.3 all three fit, so 57.3 is used here.
