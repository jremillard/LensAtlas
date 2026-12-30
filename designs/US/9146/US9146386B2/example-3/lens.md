# Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8

- lens: US9146386B2/example-3
- source: US9146386B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107
- f_number: 4.3 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical element, zoom lens, optical apparatus,
method for manufacturing optical element and method for manufacturing zoom lens". It has 17 elements
with spherical surfaces only. The focal length is 30 to 107 mm at f/4.3 to 5.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d31 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 4.3 | not given | 2.29727 | 11.85041 | 15.03736 | 0.500238 |
| 2 | 60 | 4.8 | not given | 12.34224 | 6.39808 | 19.9821 | 0.500371 |
| 3 | 107 | 5.8 | not given | 16.45053 | 0.86562 | 28.80352 | 0.500736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.1574 | 2.5 | 1.51823 / 58.89 | element 1 |
| 2 | -84.3301 | 0.1 | air |  |
| 3 | 28.3895 | 1.1 | 1.7847 / 26.3 | element 2 |
| 4 | 18.9466 | 4.4 | 1.49782 / 82.56 | element 3 |
| 5 | 419.5247 | d5 | air |  |
| 6 | -223.8932 | 0.8 | 1.741 / 52.67 | element 4 |
| 7 | 27.9983 | 1.1 | air |  |
| 8 | -41.3655 | 0.8 | 1.741 / 52.67 | element 5 |
| 9 | 12.3312 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 160.764 | 1.2 | air |  |
| 11 | -21.0724 | 0.8 | 1.741 / 52.67 | element 7 |
| 12 | 459.44 | d12 | air |  |
| 13 | infinity | 0.42422 | air | stop |
| 14 | 122.4843 | 2 | 1.5168 / 64.12 | element 8 |
| 15 | -28.4773 | 4.54719 | air |  |
| 16 | 27.1989 | 2.8 | 1.49782 / 82.56 | element 9 |
| 17 | -15.549 | 0.8 | 1.801 / 34.96 | element 10 |
| 18 | -56.2214 | 0.1 | air |  |
| 19 | 12.4713 | 2.4 | 1.51742 / 52.32 | element 11 |
| 20 | -468.0896 | 1.7 | air |  |
| 21 | -438.842 | 0.8 | 1.84666 / 23.78 | element 12 |
| 22 | 28.7077 | 1.6 | 1.48749 / 70.45 | element 13 |
| 23 | -69.412 | 2.6225 | air |  |
| 24 | 112.2112 | 2 | 1.80518 / 25.43 | element 14 |
| 25 | -15.9263 | 0.5 | 1.8044 / 39.57 | element 15 |
| 26 | 15.8839 | 1.4 | air |  |
| 27 | infinity | 2.3924 | air |  |
| 28 | 24.2073 | 2.1 | 1.64769 / 33.79 | element 16 |
| 29 | -21.1678 | 1.1 | air |  |
| 30 | -9.8464 | 1 | 1.795 / 45.3 | element 17 |
| 31 | -27.4317 | d31 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 33 | infinity | 4.6 | air |  |
| 34 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 35 | infinity | 0.3 | air |  |
| 36 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49996 | mm | 0.015 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49996 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49996 | mm | 0.0535 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
