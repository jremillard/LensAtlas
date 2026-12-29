# Zoom lens, 19 elements, 81.42 to 196 mm, f/2.88 to 2.9

- lens: US5654826A/embodiment-2
- source: US5654826A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 81.42 to 196
- f_number: 2.88 to 2.9
- half_field_deg: 15.17 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having a vibration reduction
function". It has 19 elements with spherical surfaces only. The focal length is 81.42 to 196 mm at
f/2.88 to 2.9, with a half field of 15.17 to 6.07 degrees. The table gives 2 positions.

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
| 1 | 81.42 | 2.88 | 15.17 | 1.92399 | 27.22503 | 18.32023 | 55.999687 |
| 2 | 196 | 2.9 | 6.07 | 38.14386 | 2.30801 | 7.01739 | 55.999789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.5399 | 2.8 | 1.804581 / 25.5 | element 1 |
| 2 | 73.4058 | 11.4 | 1.49782 / 82.52 | element 2 |
| 3 | -570.0625 | 0.1 | air |  |
| 4 | 118.0775 | 5.7 | 1.49782 / 82.52 | element 3 |
| 5 | 1042.072 | d5 | air |  |
| 6 | 322.9129 | 2.1 | 1.748099 / 52.3 | element 4 |
| 7 | 122.5766 | 3.85 | air |  |
| 8 | -118.7333 | 3.5 | 1.804581 / 25.5 | element 5 |
| 9 | -61.433 | 1.6 | 1.56384 / 60.69 | element 6 |
| 10 | 262.6262 | 19.63071 | air |  |
| 11 | -119.9235 | 1.5 | 1.58913 / 61.09 | element 7 |
| 12 | 42.1223 | 4.5 | 1.804581 / 25.5 | element 8 |
| 13 | 118.041 | 2.4 | air |  |
| 14 | -181.3955 | 1.8 | 1.796681 / 45.37 | element 9 |
| 15 | 139.166 | d15 | air |  |
| 16 | 302.278 | 3.3 | 1.58267 / 46.42 | element 10 |
| 17 | -143.1747 | 0.1 | air |  |
| 18 | 143.717 | 6.9 | 1.518601 | element 11 |
| 19 | -49.941 | 1.6 | 1.804581 / 25.5 | element 12 |
| 20 | -113.3388 | d20 | air |  |
| 21 | 35.6047 | 4.5856 | 1.49782 / 82.52 | element 13 |
| 22 | 40.1635 | 4 | air |  |
| 23 | 49.5891 | 6.8043 | 1.603001 / 65.42 | element 14 |
| 24 | -183.9129 | 7 | air |  |
| 25 | -91.5083 | 2 | 1.6727 / 32.1 | element 15 |
| 26 | 216.2384 | 11 | air |  |
| 27 | 40.7254 | 2.2 | 1.595071 / 35.51 | element 16 |
| 28 | 30.6237 | 2.3696 | air |  |
| 29 | 71.2512 | 3 | 1.716999 / 48.04 | element 17 |
| 30 | 455.0823 | 5 | air |  |
| 31 | -61.3146 | 3.2887 | 1.804581 / 25.5 | element 18 |
| 32 | -44.3935 | 3.1258 | air |  |
| 33 | -29.0066 | 3.3761 | 1.772789 / 49.45 | element 19 |
| 34 | -44.4133 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.42 | mm | 0.326 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56 | mm | 0.224 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56 | mm | 0.224 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands in front of the last lens group. It does not say at what distance, so surface 21
  next to it is used.
