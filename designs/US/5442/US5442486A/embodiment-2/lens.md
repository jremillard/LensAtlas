# Zoom lens, 18 elements, 1199.958 to 1699.929 mm, f/5.8 to 8.3

- lens: US5442486A/embodiment-2
- source: US5442486A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1199.958 to 1699.929
- f_number: 5.8 to 8.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super-telephoto zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 1199.958 to 1699.929 mm at f/5.8 to 8.3. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 18. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d17 | d24 | d32 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 1199.9585 | 5.8 | not given | 84.617 | 55.2948 | 32.4719 | 192.5896 |
| 2 | 1449.9576 | not given | not given | 92.6506 | 27.1697 | 52.5601 | 192.5892 |
| 3 | 1699.9292 | 8.3 | not given | 99.4616 | 3.4633 | 69.4517 | 192.5886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 662.496 | 15.5 | 1.49782 / 82.6 | element 1 |
| 2 | -1331.12 | 2 | air |  |
| 3 | 362.28 | 27 | 1.49782 / 82.6 | element 2 |
| 4 | -594.822 | 8.2 | air |  |
| 5 | -551.673 | 7 | 1.7495 / 35.2 | element 3 |
| 6 | 931.399 | 0.3 | air |  |
| 7 | 271.38 | 19 | 1.49782 / 82.6 | element 4 |
| 8 | 4380.755 | 174.4226 | air |  |
| 9 | -725.319 | 4.5 | 1.80458 / 25.5 | element 5 |
| 10 | -333.326 | 3.8 | 1.6968 / 55.6 | element 6 |
| 11 | 146.921 | 9 | air |  |
| 12 | -707.821 | 9.8 | 1.80458 / 25.5 | element 7 |
| 13 | -93.487 | 2.8 | 1.79631 / 40.9 | element 8 |
| 14 | 573.01 | 16.1826 | air |  |
| 15 | 2101.62 | 4.2 | 1.7495 / 35.2 | element 9 |
| 16 | 278.151 | 11.6 | 1.49782 / 82.6 | element 10 |
| 17 | -133.619 | d17 | air |  |
| 18 | 145.569 | 7.3 | 1.74 / 28.2 | element 11 |
| 19 | -188.766 | 2.9 | 1.7335 / 51.1 | element 12 |
| 20 | 103.723 | 7 | air |  |
| 21 | -165.421 | 3.7 | 1.79668 / 45.4 | element 13 |
| 22 | 338.633 | 0.1 | air |  |
| 23 | 88.774 | 4 | 1.6727 / 32.2 | element 14 |
| 24 | 91.784 | d24 | air |  |
| 25 | 105.641 | 8.9 | 1.64 / 60 | element 15 |
| 26 | -374.291 | 4 | 1.79631 / 40.9 | element 16 |
| 27 | 111.205 | 5 | air |  |
| 28 | 261.949 | 8.1 | 1.48749 / 70.4 | element 17 |
| 29 | -182.824 | 5 | air |  |
| 30 | 179.824 | 5.7 | 1.48749 / 70.4 | element 18 |
| 31 | -3937.673 | 120 | air |  |
| 32 | infinity | d32 | air |  |
| 33 | infinity | 2 | 1.5168 / 64.1 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1199.9585 | mm | 4.8 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1449.9576 | mm | 5.8 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1699.9292 | mm | 6.8 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 192.5863 | mm | 0.77 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 192.5863 | mm | 0.77 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 192.5863 | mm | 0.85 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it lies between the first and the second lens unit. It does not say at what distance, so
  surface 18 next to it is used.
