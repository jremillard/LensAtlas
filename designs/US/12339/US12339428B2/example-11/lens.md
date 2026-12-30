# Zoom lens, 19 elements, 24.726 to 85.004 mm, f/3.65 to 4.5

- lens: US12339428B2/example-11
- source: US12339428B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.726 to 85.004
- f_number: 3.65 to 4.5
- half_field_deg: 43.52 to 13.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 19 elements and 2 aspheric surfaces. The focal
length is 24.726 to 85.004 mm at f/3.65 to 4.5, with a half field of 43.52 to 13.67 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d27 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72587 | 3.65039 | 43.5247 | 1.5 | 13.72037 | 8.9515 | 1.97894 | 10.03133 | 11.706871 |
| 2 | 50.00755 | 4.0002 | 22.45389 | 24.03902 | 5.30562 | 2.76337 | 1.51459 | 16.6838 | 19.349193 |
| 3 | 85.00361 | 4.50024 | 13.66502 | 40.38368 | 1.5 | 0.3 | 1.15589 | 19.50588 | 30.040478 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 112.4996 | 4.3442 | 1.48749 / 70.32 | element 2 |
| 3 | 642.3642 | 0.1 | air |  |
| 4 | 64.3082 | 6.0839 | 1.48749 / 70.32 | element 3 |
| 5 | 1033.4518 | d5 | air |  |
| 6 | 91.5822 | 1.2 | 1.816 / 46.59 | element 4 |
| 7 | 16.7434 | 5.0969 | air |  |
| 8 | -135.4549 | 1.1 | 1.670176 / 50.66 | element 5 |
| 9 | 31.8729 | 0.1 | air |  |
| 10 | 24.8799 | 4.1715 | 1.84666 / 23.8 | element 6 |
| 11 | -336.6794 | 1.4309 | air |  |
| 12 | -32.2164 | 1 | 1.816 / 46.59 | element 7 |
| 13 | -277.8484 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 41.4933 | 2.7587 | 1.8485 / 43.79 | element 8 |
| 16 | -1372.9949 | 0.5 | air |  |
| 17 | 55.1173 | 0.9 | 1.847939 / 34.87 | element 9 |
| 18 | 24.3945 | 4.0805 | 1.586546 / 56.69 | element 10 |
| 19 | -76.2325 | 1.8582 | air |  |
| 20 | -25.5665 | 1 | 1.847872 / 34.04 | element 11 |
| 21 | -37.7016 | d21 | air |  |
| 22 | 46.4011 | 6.1027 | 1.816 / 46.59 | element 12 |
| 23 | -43.4919 | 1 | 1.847083 / 26.59 | element 13 |
| 24 | 397.5382 | 0.1 | air |  |
| 25 | 28.7499 | 1.1 | 1.85026 / 32.35 | element 14 |
| 26 | 18 | 11.1086 | 1.48749 / 70.32 | element 15 |
| 27 | -25.6478 | d27 | air | asphere |
| 28 | -713.8966 | 3.6653 | 1.84666 / 23.8 | element 16 |
| 29 | -42 | 1 | 1.796882 / 45.28 | element 17 |
| 30 | 31.7158 | d30 | air | asphere |
| 31 | -19.7135 | 1.4 | 1.536206 / 62.26 | element 18 |
| 32 | -42.7591 | 0.1 | air |  |
| 33 | 217.194 | 3.3164 | 1.68376 / 37.57 | element 19 |
| 34 | -160 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | 6.15332E-05 | -2.11407E-07 | 7.47121E-10 | -1.12141E-12 |
| 30 | 0 | -1.68999E-05 | 1.65258E-07 | -4.68439E-10 | 7.74341E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72587 | mm | 0.0989 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.70677 | mm | 0.0468 | printed | lens table of Example 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.5247 deg, position 1 | 21.27 | mm | 0.425 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 50.00755 | mm | 0.2 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.349 | mm | 0.0774 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 85.00361 | mm | 0.34 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.0402 | mm | 0.12 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field at position 2: the patent prints -22.45389, with a minus sign that has no meaning here.
