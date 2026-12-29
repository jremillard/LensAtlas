# Zoom lens, 19 elements, 71.8 to 171 mm, f/4.49 to 5.81

- lens: US10261292B2/example-4
- source: US10261292B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 171
- f_number: 4.49 to 5.81
- half_field_deg: 16.75 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method for producing variable power optical system". It has 19 elements and 3 aspheric surfaces. The
focal length is 71.8 to 171 mm at f/4.49 to 5.81, with a half field of 16.75 to 7.05 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d18 | d33 |
|---|---|---|---|---|---|---|
| 1 | 71.8 | 4.49 | 16.75 | 3 | 51.61 | 45.980248 |
| 2 | 105 | 4.95 | not given | 16.35 | 29.73 | 54.520463 |
| 3 | 171 | 5.81 | 7.05 | 29.63 | 2.26 | 68.747533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.29 | 2.53 | 1.58913 / 61.22 | element 1 |
| 2 | 36.5 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 32.34 | 13.84 | air | asphere |
| 4 | 49.85 | 6 | 1.78472 / 25.64 | element 3 |
| 5 | 160.84 | 5.95 | air |  |
| 6 | -102.97 | 0.2 | 1.56093 / 36.64 | element 4, asphere |
| 7 | -101.81 | 1.8 | 1.801 / 34.92 | element 5 |
| 8 | 181.76 | 2.1 | air |  |
| 9 | 63.72 | 7 | 1.62299 / 58.12 | element 6, asphere |
| 10 | -118.25 | 0.1 | air |  |
| 11 | 110.6 | 1.84 | 1.79504 / 28.69 | element 7 |
| 12 | 34.5 | 7.5 | 1.56883 / 56 | element 8 |
| 13 | -1145.44 | d13 | air |  |
| 14 | -214.52 | 1.45 | 1.6968 / 55.52 | element 9 |
| 15 | 48.73 | 4.5 | 1.80809 / 22.74 | element 10 |
| 16 | 128.2 | 1.8 | air |  |
| 17 | -105.54 | 1.45 | 1.59319 / 67.9 | element 11 |
| 18 | 127.16 | d18 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 53.73 | 4 | 1.49782 / 82.57 | element 12 |
| 21 | -87.39 | 0.1 | air |  |
| 22 | 46.05 | 5 | 1.49782 / 82.57 | element 13 |
| 23 | -67.33 | 1.41 | 1.902 / 25.26 | element 14 |
| 24 | 218.68 | 16.82 | air |  |
| 25 | 63.38 | 4.5 | 1.902 / 25.26 | element 15 |
| 26 | -46.65 | 1.5 | 1.741 / 52.76 | element 16 |
| 27 | 106.75 | 5.03 | air |  |
| 28 | -215.29 | 1.5 | 2.00069 / 25.46 | element 17 |
| 29 | 42.88 | 4.93 | air |  |
| 30 | 74.24 | 4.5 | 1.85026 / 32.35 | element 18 |
| 31 | -76.5 | 9.75 | air |  |
| 32 | -28.93 | 1.41 | 1.79504 / 28.69 | element 19 |
| 33 | -56.04 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.69021E-06 | 5.54096E-12 | 7.83798E-13 | -6.49343E-16 |
| 6 | -1 | -1.58234E-08 | -6.5432E-10 | 1.68055E-12 | -1.66708E-15 |
| 9 | -1 | -4.30423E-07 | 3.77549E-10 | -9.17482E-13 | 8.05198E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.96 | mm | 0.184 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.75 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.49 | mm | 0.218 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 171 | mm | 0.684 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.68 | mm | 0.275 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.05 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 21.6 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Field: the plots of the patent are labelled up to this height for every position.
