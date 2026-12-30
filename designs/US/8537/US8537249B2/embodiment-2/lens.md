# Zoom lens, 15 elements, 16.48 mm, f/3.61

- lens: US8537249B2/embodiment-2
- source: US8537249B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 3.61
- half_field_deg: 36.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The focal length is 16.48
mm at f/3.61, with a half field of 36.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5298 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2503 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.7619 | 8.7574 | 1.72916 / 54.7 | element 2 |
| 3 | -533.4328 | 0.156 | 1.5134 / 52.9 | element 3 |
| 4 | -311.705 | 1 | air | asphere |
| 5 | -416.281 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.3501 | 4.0776 | air |  |
| 7 | -36.991 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 29.684 | 0.15 | air |  |
| 9 | 21.3708 | 2.4532 | 1.94595 / 18 | element 6 |
| 10 | 152.7479 | 27.0836 | air |  |
| 11 | 13.3548 | 2.9793 | 1.68893 / 31.2 | element 7 |
| 12 | 94.6486 | 0.15 | air |  |
| 13 | 27.102 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.8005 | 3.1816 | 1.5067 / 70.5 | element 9 |
| 15 | 190.7322 | 1.6818 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.371 | 3.1828 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.0417 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -17.9199 | 3.1721 | air |  |
| 20 | 81.1322 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.774 | 2.2291 | air |  |
| 22 | -10.4695 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | -423.5805 | 3.2027 | 1.7495 / 35 | element 14 |
| 24 | -12.1271 | 15.2323 | air |  |
| 25 | 22.2994 | 5.3103 | 1.5067 / 70.5 | element 15 |
| 26 | -198.6113 | 14.651722 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.79184E-06 | -7.64307E-10 | 2.77825E-09 | -1.90358E-11 |
| 7 | 0 | 9.11328E-06 | -1.60174E-07 | 2.77825E-09 | -1.90358E-11 |
| 15 | 0 | 9.14004E-05 | 2.76016E-07 | 6.22866E-10 | 2.05654E-11 |
| 17 | 0 | -8.6338E-06 | 2.84986E-07 | -1.63225E-08 | 3.33639E-10 |
| 26 | 0 | 1.11367E-05 | -4.41687E-08 | -1.22957E-11 | 4.88463E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 36.5298 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.6517). The
  patent means something else, or the number was misread.
- The space after surface 4, 10, 15, 19, 24 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
