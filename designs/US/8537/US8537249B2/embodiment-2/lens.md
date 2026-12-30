# Zoom lens, 15 elements, 16.48 to 77.6 mm, f/3.60531 to 5.76852

- lens: US8537249B2/embodiment-2
- source: US8537249B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 77.6
- f_number: 3.60531 to 5.76852
- half_field_deg: 36.5298 to 7.5853
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The focal length is 16.48
to 77.6 mm at f/3.60531 to 5.76852, with a half field of 36.53 to 7.585 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.60531 | 36.5298 | 1 | 27.0836 | 1.6818 | 3.1 | 15.3044 | 14.949192 |
| 2 | 35.757 | 4.94448 | 16.3173 | 15.1832 | 11.7542 | 2.8279 | 7.2982 | 11.1062 | 14.949077 |
| 3 | 77.6 | 5.76852 | 7.5853 | 27.1818 | 1.0008 | 1.5826 | 12.0993 | 6.3054 | 14.948499 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2503 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.7619 | 8.7574 | 1.72916 / 54.7 | element 2 |
| 3 | -533.4328 | 0.156 | 1.5134 / 52.9 | element 3 |
| 4 | -311.705 | d4 | air | asphere |
| 5 | -416.281 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.3501 | 4.0776 | air |  |
| 7 | -36.991 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 29.684 | 0.15 | air |  |
| 9 | 21.3708 | 2.4532 | 1.94595 / 18 | element 6 |
| 10 | 152.7479 | d10 | air |  |
| 11 | 13.3548 | 2.9793 | 1.68893 / 31.2 | element 7 |
| 12 | 94.6486 | 0.15 | air |  |
| 13 | 27.102 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.8005 | 3.1816 | 1.5067 / 70.5 | element 9 |
| 15 | 190.7322 | d15 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.371 | 3.1828 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.0417 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -17.9199 | d19 | air |  |
| 20 | 81.1322 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.774 | 2.2291 | air |  |
| 22 | -10.4695 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | -423.5805 | 3.2027 | 1.7495 / 35 | element 14 |
| 24 | -12.1271 | d24 | air |  |
| 25 | 22.2994 | 5.3103 | 1.5067 / 70.5 | element 15 |
| 26 | -198.6113 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.79184E-06 | -7.64307E-10 | 0 | 0 |
| 7 | 0 | 9.11328E-06 | -1.60174E-07 | 2.77825E-09 | -1.90358E-11 |
| 15 | 0 | 9.14004E-05 | 2.76016E-07 | 6.22866E-10 | 2.05654E-11 |
| 17 | 0 | -8.63380E-06 | 2.84986E-07 | -1.63225E-08 | 3.33639E-10 |
| 26 | 0 | 1.11367E-05 | -4.41687E-08 | -1.22957E-11 | 4.88463E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35.757 | mm | 0.143 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.5298 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 16.3173 deg, position 2 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_3 | image height of the chief ray, magnitude | 7.5853 deg, position 3 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
