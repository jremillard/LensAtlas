# Zoom lens, 19 elements, 81.5 to 196 mm, f/2.88 to 2.9

- lens: US5654826A/embodiment-1
- source: US5654826A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 81.5 to 196
- f_number: 2.88 to 2.9
- half_field_deg: 15.32 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having a vibration reduction
function". It has 19 elements with spherical surfaces only. The focal length is 81.5 to 196 mm at
f/2.88 to 2.9, with a half field of 15.32 to 6.12 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 81.5 | 2.88 | 15.32 | 1.92399 | 27.22503 | 16.7 | 57.985552 |
| 2 | 196 | 2.9 | 6.12 | 38.13447 | 2.32353 | 5.39102 | 57.985674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.5399 | 2.8 | 1.804581 / 25.5 | element 1 |
| 2 | 73.4058 | 11.4 | 1.49782 / 82.52 | element 2 |
| 3 | -570.0625 | 0.1 | air |  |
| 4 | 118.0775 | 5.7 | 1.49782 / 92.52 | element 3 |
| 5 | 1042.0718 | d5 | air |  |
| 6 | 322.9129 | 2.1 | 1.748099 / 52.3 | element 4 |
| 7 | 122.5766 | 3.85 | air |  |
| 8 | -118.7333 | 3.5 | 1.804581 / 25.5 | element 5 |
| 9 | -61.433 | 1.6 | 1.56384 / 60.69 | element 6 |
| 10 | 262.6262 | 19.6307 | air |  |
| 11 | -119.9235 | 1.5 | 1.58913 / 61.09 | element 7 |
| 12 | 42.1223 | 4.5 | 1.804581 / 25.5 | element 8 |
| 13 | 118.041 | 2.4 | air |  |
| 14 | -181.3955 | 1.8 | 1.796681 / 45.37 | element 9 |
| 15 | 139.166 | d15 | air |  |
| 16 | 302.278 | 3.3 | 1.58267 / 46.42 | element 10 |
| 17 | -143.1747 | 0.1 | air |  |
| 18 | 143.717 | 6.9 | 1.518601 / 69.98 | element 11 |
| 19 | -49.941 | 1.6 | 1.804581 / 25.5 | element 12 |
| 20 | -113.3388 | d20 | air |  |
| 21 | 36.6067 | 4.8468 | 1.49782 / 82.52 | element 13 |
| 22 | 46.2861 | 3.6289 | air |  |
| 23 | 84.1217 | 4.3123 | 1.593189 / 67.87 | element 14 |
| 24 | -491.6227 | 2.8555 | air |  |
| 25 | -111.2332 | 2 | 1.79504 / 28.56 | element 15 |
| 26 | -420.6652 | 20.4975 | air |  |
| 27 | 128.7233 | 3.2589 | 1.772789 / 49.45 | element 16 |
| 28 | -396.127 | 2.5 | air |  |
| 29 | 97.5833 | 2 | 1.804581 / 25.5 | element 17 |
| 30 | 80.2047 | 2.9334 | air |  |
| 31 | 458.0063 | 3.296 | 1.79631 / 40.9 | element 18 |
| 32 | -88.9133 | 5.241 | air |  |
| 33 | -37.5559 | 2 | 1.772789 / 49.45 | element 19 |
| 34 | -199.2469 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.5 | mm | 0.326 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.98513 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.98513 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands in front of the last lens group. It does not say at what distance, so surface 21
  next to it is used.
- The patent prints the Abbe number 92.52 for element 3. The same glass has 82.52 elsewhere in the
  table.
