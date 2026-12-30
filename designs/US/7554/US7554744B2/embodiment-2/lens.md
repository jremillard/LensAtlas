# Zoom lens, 12 elements, 1 mm, f/2.87

- lens: US7554744B2/embodiment-2
- source: US7554744B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens system and image-pickup apparatus". It
has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0861 | 0.27 | 1.90366 / 31.1 | element 1 |
| 2 | 7.0926 | 0.923 | 1.497 / 81.6 | element 2 |
| 3 | -43.0379 | 0.037 | air |  |
| 4 | 6.6344 | 0.724 | 1.603 / 65.5 | element 3 |
| 5 | 40.4514 | 0.168 | air |  |
| 6 | 33.3053 | 0.112 | 1.883 / 40.8 | element 4 |
| 7 | 1.8894 | 0.762 | air |  |
| 8 | -7.1286 | 0.13 | 1.883 / 40.8 | element 5 |
| 9 | 7.6737 | 0.186 | air |  |
| 10 | 4.3547 | 0.373 | 1.94596 / 18 | element 6 |
| 11 | 33.4058 | 8.395 | air |  |
| 12 | infinity | 0.223 | air | stop |
| 13 | 2.7649 | 0.233 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 27.5363 | 1.641 | air |  |
| 15 | -35.1305 | 0.385 | 1.7433 / 49.2 | element 8 |
| 16 | -1.2655 | 0.074 | 1.64769 / 33.8 | element 9 |
| 17 | -7.4522 | 0.279 | air |  |
| 18 | 13.1023 | 0.093 | 1.883 / 40.8 | element 10 |
| 19 | 2.7925 | 0.279 | air |  |
| 20 | 2.8183 | 0.506 | 1.8042 / 46.5 | element 11, asphere |
| 21 | -2.7342 | 0.093 | 1.90366 / 31.1 | element 12 |
| 22 | -41.2661 | 2.196 | air |  |
| 23 | infinity | 0.388 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.151077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -6.63762E-03 | 3.09178E-03 | -8.00163E-03 | 5.53125E-03 |
| 20 | 0 | -1.42867E-02 | -5.22241E-03 | 5.11481E-03 | -4.23492E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.149 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 14, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Lengths are divided by the shortest focal length.
- The text says that this lens also has an aspheric surface at the front of the fourth group
  (surface 15), and the third example prints one. The table of this example prints only two. Without
  it rays at the edge of the beam miss by about 0.02 times the focal length.
- The patent prints spaces for focal lengths of 3.197 and 14.097 too. With them the lens gives 3.135
  and 13.36 and the image moves, so a number of the first group is probably misprinted. Only the
  wide position is given here.
- Field: 42.89 degrees is printed for the wide position. It does not fit the image height at the
  other positions (about 35 degrees to each side would), so it was left out.
