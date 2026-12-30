# Zoom lens, 13 elements, 100 to 299.698 mm, f/4.5

- lens: US5272564A/embodiment-2
- source: US5272564A
- example: Table 2 (Second Embodiment), in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 299.698
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 13
elements with spherical surfaces only. The focal length is 100 to 299.698 mm at f/4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 2.669 | 38.983 | 20.567 | 66.003185 |
| 2 | 199.697 | 4.5 | not given | 41.124 | 19.71 | 1.384 | 66.007641 |
| 3 | 299.698 | 4.5 | not given | 53.943 | 0.438 | 7.838 | 66.0056 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.7 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | 4521.274 | 14.08 | air |  |
| 3 | 81.2 | 3 | 1.80454 / 39.6 | element 2 |
| 4 | 53.4 | 11.7 | 1.49782 / 82.6 | element 3 |
| 5 | 759.864 | 2.69 | air |  |
| 6 | 3000 | 3.5 | 1.79631 / 40.9 | element 4 |
| 7 | 287.802 | d7 | air |  |
| 8 | -807 | 2.5 | 1.65844 / 50.8 | element 5 |
| 9 | 44.76 | 12 | air |  |
| 10 | -54.3 | 2.5 | 1.6968 / 55.6 | element 6 |
| 11 | 62 | 3.5 | 1.86074 / 23 | element 7 |
| 12 | -712.817 | d12 | air |  |
| 13 | 137 | 5.8 | 1.5186 / 70.1 | element 8 |
| 14 | -35.1 | 2.8 | 1.80384 / 33.9 | element 9 |
| 15 | -60.378 | d15 | air |  |
| 16 | 53.7 | 5 | 1.49782 / 82.8 | element 10 |
| 17 | -281.245 | 8 | air |  |
| 18 | -872 | 3 | 1.7552 / 27.6 | element 11 |
| 19 | 236.527 | 41 | air |  |
| 20 | 122.5 | 4 | 1.53172 / 49.1 | element 12 |
| 21 | -250 | 4.3 | air |  |
| 22 | -37.7 | 3 | 1.51454 / 54.6 | element 13 |
| 23 | -92.967 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 2 (Second Embodiment) in text.md |
| f_2 | focal length | position 2 | 199.697 | mm | 0.799 | printed | lens table of Table 2 (Second Embodiment) in text.md |
| f_3 | focal length | position 3 | 299.698 | mm | 1.2 | printed | lens table of Table 2 (Second Embodiment) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 16. Its distance is not printed.
- The printed back distance is 66.055 mm at all positions, the calculated one 66.005 mm. One of the
  numbers has a small misprint.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
