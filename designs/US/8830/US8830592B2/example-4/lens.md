# Zoom lens, 15 elements, 16.48 to 29.1 mm, f/4.35 to 5.68

- lens: US8830592B2/example-4
- source: US8830592B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 29.1
- f_number: 4.35 to 5.68
- half_field_deg: 53.12 to 36.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal length is 16.48 to
29.1 mm at f/4.35 to 5.68, with a half field of 53.12 to 36.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d26 |
|---|---|---|---|---|---|
| 1 | 16.48 | 4.35 | 53.12 | 22.85014 | 38.262178 |
| 2 | 24 | 5.14 | 41.82 | 8.59216 | 51.331485 |
| 3 | 29.1 | 5.68 | 36.38 | 3.11601 | 60.194975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.3543 | 3 | 1.74443 / 49.53 | element 1, asphere |
| 2 | 15.3606 | 11 | air | asphere |
| 3 | 236.832 | 3 | 1.5168 / 64.12 | element 2 |
| 4 | 70 | 1 | 1.55389 / 38.09 | element 3 |
| 5 | 3985.5156 | 4.5 | air | asphere |
| 6 | -67.6319 | 2 | 1.816 / 46.63 | element 4 |
| 7 | 15.1899 | 7.5 | 1.60342 / 38.02 | element 5 |
| 8 | 43.375 | 0.1 | air |  |
| 9 | 27.7464 | 5.5 | 1.71736 / 29.52 | element 6 |
| 10 | -157.9244 | d10 | air |  |
| 11 | 49.1344 | 1 | 1.804 / 46.58 | element 7 |
| 12 | 16.8331 | 2.5 | 1.5168 / 64.12 | element 8 |
| 13 | 146.9875 | 0.1 | air |  |
| 14 | 25.6591 | 2.5 | 1.49782 / 82.56 | element 9 |
| 15 | 599.0698 | 6.00001 | air |  |
| 16 | infinity | 0.7 | air | stop |
| 17 | 29.3063 | 2.5 | 1.49782 / 82.56 | element 10 |
| 18 | -61.3653 | 4.6 | air |  |
| 19 | -50.5351 | 8 | 1.744 / 44.79 | element 11 |
| 20 | -67.6742 | 2 | air |  |
| 21 | -79.7962 | 1 | 1.755 / 52.29 | element 12 |
| 22 | 18.3139 | 5 | 1.51823 / 58.89 | element 13 |
| 23 | -20.4715 | 0.1 | air |  |
| 24 | -60.2074 | 5.5 | 1.49782 / 82.56 | element 14 |
| 25 | -12.2737 | 1 | 1.83481 / 42.72 | element 15 |
| 26 | -31.7192 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 12.2493 | 1.31283E-06 | 1.06752E-09 | 1.38001E-13 | -8.11754E-16 | 1.0966E-18 |
| 2 | -1.2095 | -5.86923E-06 | -7.67156E-09 | -1.78993E-11 | -5.48129E-14 | 2.8144E-16 |
| 5 | 0 | 2.47964E-05 | 2.84299E-08 | 0 | -1.7274E-13 | -2.104E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.26 | mm | 0.153 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 53.12 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.33 | mm | 0.205 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.2 | mm | 0.241 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 24.8877). The
  patent means something else, or the number was misread.
