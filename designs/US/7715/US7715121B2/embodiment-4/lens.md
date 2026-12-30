# Zoom lens, 14 elements, 14 to 18 mm, f/4.06 to 4.68

- lens: US7715121B2/embodiment-4
- source: US7715121B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 18
- f_number: 4.06 to 4.68
- half_field_deg: 57.8 to 49.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 14 elements and 2 aspheric surfaces. The focal length is 14 to 18
mm at f/4.06 to 4.68, with a half field of 57.8 to 49.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | 4.06 | 57.8 | 11.87 | 15.33 | 2.01 | 40.309566 |
| 2 | 16 | 4.41 | 53.4 | 8.6 | 13.58 | 7.11 | 40.231981 |
| 3 | 18 | 4.68 | 49.6 | 5.65 | 11.26 | 9.87 | 42.737241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.3327 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 27.0408 | 5.4 | air |  |
| 3 | 40.9874 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 15.6816 | 9.23 | air | asphere |
| 5 | 98.3656 | 7 | 1.65412 / 39.7 | element 3 |
| 6 | -39.4491 | 1.8 | 1.60311 / 60.6 | element 4 |
| 7 | 20.2006 | d7 | air |  |
| 8 | -107.31 | 3.05 | 1.72825 / 28.5 | element 5 |
| 9 | -27.3445 | 1.14 | air |  |
| 10 | -19.6593 | 1.2 | 1.60311 / 60.6 | element 6 |
| 11 | -56.9082 | 0.2 | air |  |
| 12 | 63.4597 | 4.2 | 1.51742 / 52.4 | element 7 |
| 13 | -26.5055 | d13 | air |  |
| 14 | infinity | 4.16 | air | stop |
| 15 | -51.7739 | 1 | 1.83481 / 42.7 | element 8 |
| 16 | 34.0735 | 0.2 | air |  |
| 17 | 21.075 | 2.69 | 1.5927 / 35.3 | element 9 |
| 18 | -71.2566 | 0.2 | air |  |
| 19 | 25.0467 | 1 | 1.834 / 37.2 | element 10 |
| 20 | 12.3888 | 6.43 | 1.497 / 81.5 | element 11 |
| 21 | -27.1084 | d21 | air |  |
| 22 | -16.7857 | 1.2 | 1.834 / 37.2 | element 12 |
| 23 | 416.0442 | 0.15 | air |  |
| 24 | 51.7229 | 8.4 | 1.497 / 81.5 | element 13 |
| 25 | -19.4338 | 0.15 | air |  |
| 26 | -125.9912 | 5 | 1.58313 / 59.4 | element 14 |
| 27 | -29.9698 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.721435 | -7.44819E-06 | 5.03521E-09 | 2.13935E-11 | -1.27243E-13 |
| 27 | 0 | 1.84594E-05 | 1.28856E-08 | 6.33452E-11 | 1.20449E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.3 | mm | 0.161 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 57.8 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.03 | mm | 0.16 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.58 | mm | 0.17 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `bf_2` is printed as 40.03 and calculates to 40.23. The back focus should lie
  near 40.3 as in the first position, so 40.03 is most likely a misprint of 40.23. The printed
  number is kept.
