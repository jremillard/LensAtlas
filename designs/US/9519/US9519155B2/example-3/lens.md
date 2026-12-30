# Zoom lens, 13 elements, 18.5 to 53.5 mm, f/3.6 to 5.2

- lens: US9519155B2/example-3
- source: US9519155B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.6 to 5.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus and method for
manufacturing the optical system". It has 13 elements and one aspheric surface. The focal length is
18.5 to 53.5 mm at f/3.6 to 5.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | not given | 32.3 | 2.6 | 12.1 | 38.163522 |
| 2 | 35 | 4 | not given | 9.7 | 8 | 6.7 | 51.74554 |
| 3 | 53.5 | 5.2 | not given | 2.2 | 12.2 | 2.5 | 67.555832 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.45 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 15.601 | 0.2 | 1.55389 / 38.09 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -145.545 | 1.5 | 1.62299 / 58.22 | element 3 |
| 5 | 39.812 | 1.1 | air |  |
| 6 | 28.306 | 3.1 | 1.78472 / 25.68 | element 4 |
| 7 | 67.883 | d7 | air |  |
| 8 | 29.022 | 0.9 | 1.84666 / 23.78 | element 5 |
| 9 | 16.347 | 4.3 | 1.51823 / 58.89 | element 6 |
| 10 | -31.176 | 0.1 | air |  |
| 11 | 23.44 | 1.8 | 1.5168 / 64.12 | element 7 |
| 12 | 59.408 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -36.2 | 2.8 | 1.85026 / 32.35 | element 8 |
| 15 | -11.078 | 0.8 | 1.804 / 46.58 | element 9 |
| 16 | 114.994 | 3 | air |  |
| 17 | -68 | 1.4 | 1.48749 / 70.45 | element 10 |
| 18 | infinity | d18 | air |  |
| 19 | -125.598 | 3.2 | 1.51742 / 52.32 | element 11 |
| 20 | -20.199 | 0.1 | air |  |
| 21 | 72.314 | 5.3 | 1.48749 / 70.45 | element 12 |
| 22 | -16.608 | 1.3 | 1.85026 / 32.35 | element 13 |
| 23 | -44.265 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.71636E-05 | 7.7696E-08 | -1.73581E-10 | 1.2795E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table prints a back focus of 54.0 mm for position 2. The lens gives 51.7 mm, and the printed
  total length of 121.9 mm less the other spaces gives 51.8 mm too, so 54.0 is a misprint. It is not
  used here.
- A4 of surface 3 is printed as 2.71636E-05. With that number rays don't focus at positions 2 and 3;
  with the opposite sign the blur is five to ten times smaller, so -2.71636E-05 is used here.
