# Zoom lens, 15 elements, 71.4 to 292 mm, f/4.2 to 5.64

- lens: US5841588A/embodiment-6
- source: US5841588A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 292
- f_number: 4.2 to 5.64
- half_field_deg: 16.7 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 15 elements with spherical surfaces only. The focal length is 71.4 to 292 mm at f/4.2 to
5.64, with a half field of 16.7 to 4.23 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.2 | 16.7 | 2.26707 | 3.18533 | 51.70377 | 25.0238 | 42.27122 |
| 2 | 150 | not given | not given | 29.11073 | 13.05253 | 20.79218 | 19.22452 | 65.86573 |
| 3 | 292 | 5.64 | 4.23 | 66.78655 | 7.91966 | 5.25307 | 2.22069 | 93.3903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.7078 | 2.2 | 1.8061 / 33.27 | element 1 |
| 2 | 90.905 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -474.4389 | 0.4 | air |  |
| 4 | 89.7631 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -9349.9556 | d5 | air |  |
| 6 | -155.3731 | 1.7 | 1.796681 / 45.37 | element 4 |
| 7 | 45.1775 | 2 | air |  |
| 8 | 35.3655 | 4.6 | 1.648311 / 33.75 | element 5 |
| 9 | 257.2371 | d9 | air |  |
| 10 | -64.8092 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 48.316 | 1.6 | air |  |
| 12 | 61.1563 | 4.3 | 1.69911 / 27.83 | element 7 |
| 13 | -113.245 | d13 | air |  |
| 14 | -312.7995 | 2 | 1.79631 / 40.9 | element 8 |
| 15 | 217.5946 | 3.6 | 1.5168 / 64.1 | element 9 |
| 16 | -72.0826 | 0.8 | air |  |
| 17 | 74.3 | 6 | 1.64 / 60.03 | element 10 |
| 18 | -34.8329 | 1.3 | 1.80384 / 33.89 | element 11 |
| 19 | -106.56 | 0.8 | air |  |
| 20 | 94.8233 | 4.1 | 1.64 / 60.03 | element 12 |
| 21 | -78.2658 | 2 | 1.80384 / 33.89 | element 13 |
| 22 | -329.8677 | d22 | air |  |
| 23 | 199.3341 | 3 | 1.69911 / 27.83 | element 14 |
| 24 | -71.7671 | 3.8 | air |  |
| 25 | -63.1707 | 1.5 | 1.772789 / 49.45 | element 15 |
| 26 | 33.8745 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
