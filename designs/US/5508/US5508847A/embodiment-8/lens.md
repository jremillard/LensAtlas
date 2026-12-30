# Zoom lens, 13 elements, 76.5 to 292 mm, f/4.32 to 5.56

- lens: US5508847A/embodiment-8
- source: US5508847A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 292
- f_number: 4.32 to 5.56
- half_field_deg: 16.3 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens for 35 mm photos". It has 13
elements with spherical surfaces only. The focal length is 76.5 to 292 mm at f/4.32 to 5.56, with a
half field of 16.3 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.32 | 16.3 | 2.7195 | 2.9937 | 50.8448 | 24.7594 | 42.377726 |
| 2 | 150 | not given | not given | 25.5358 | 13.2937 | 22.0377 | 17.8495 | 67.794265 |
| 3 | 292 | 5.56 | 4.05 | 58.8423 | 10.4787 | 2.3511 | 1.8495 | 105.814438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 505.495 | 1.8 | 1.80454 / 39.6 | element 1 |
| 2 | 84.945 | 7.2 | 1.49782 / 82.5 | element 2 |
| 3 | -260.522 | 0.4 | air |  |
| 4 | 84.39 | 5.9 | 1.603 / 65.4 | element 3 |
| 5 | -2033.468 | d5 | air |  |
| 6 | -117.357 | 1.7 | 1.77279 / 45.9 | element 4 |
| 7 | 47.537 | 2 | air |  |
| 8 | 36.074 | 4.6 | 1.60342 / 38 | element 5 |
| 9 | 1195.267 | d9 | air |  |
| 10 | -71.597 | 1.5 | 1.84042 / 43.4 | element 6 |
| 11 | 44.275 | 1 | air |  |
| 12 | 51.89 | 4.2 | 1.75692 / 31.62 | element 7 |
| 13 | -123.012 | d13 | air |  |
| 14 | 82.496 | 1.5 | 1.62004 / 36.3 | element 8 |
| 15 | 48.373 | 5.4 | 1.5186 / 70 | element 9 |
| 16 | -62.147 | 0.2 | air |  |
| 17 | 56.255 | 5.8 | 1.603 / 65.4 | element 10 |
| 18 | -40.874 | 1.4 | 1.80384 / 33.9 | element 11 |
| 19 | -386.775 | d19 | air |  |
| 20 | 2638.718 | 2.3 | 1.86074 / 23 | element 12 |
| 21 | -89.45 | 3.8 | air |  |
| 22 | -84.533 | 1.5 | 1.77279 / 49.5 | element 13 |
| 23 | 35.104 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 293.435). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 2 is printed as 88.945 and taken as 84.945. With this
  change the printed focal lengths follow, and the printed image distances of the three positions
  too (42.3778, 67.7948 and 105.7953).
- Stop: the text puts it in front of surface 14, as the first part of the fourth lens group, but
  does not print the distance.
