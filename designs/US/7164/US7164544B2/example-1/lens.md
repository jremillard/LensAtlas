# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7164544B2/example-1
- source: US7164544B2
- example: Example 1 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 294 mm at
f/4.14, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.586 / 58.6 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 150.401 | 8.04 | 1.60311 / 60.6 | element 1 |
| 4 | -313.692 | 0.15 | air |  |
| 5 | 66.327 | 8.15 | 1.60311 / 60.6 | element 2 |
| 6 | 201.453 | 4.22 | 1.63555 / 22.7 | element 3 |
| 7 | -356.398 | 0.33 | air | asphere |
| 8 | -330.18 | 3.4 | 1.84666 / 23.8 | element 4 |
| 9 | 95.662 | 0.15 | air |  |
| 10 | 48.361 | 7.95 | 1.48749 / 70.2 | element 5 |
| 11 | 122.204 | 4.88 | air |  |
| 12 | 48.049 | 3 | 1.7725 / 49.6 | element 6 |
| 13 | 33.156 | 11.77 | air |  |
| 14 | infinity | 4 | air | stop |
| 15 | 217.377 | 2.69 | 1.84666 / 23.8 | element 7 |
| 16 | -291.113 | 2 | 1.883 / 40.8 | element 8 |
| 17 | 81.708 | 31.54 | air |  |
| 18 | 51.063 | 1.6 | 1.84666 / 23.8 | element 9 |
| 19 | 21.417 | 6.71 | 1.59551 / 39.2 | element 10 |
| 20 | -114.152 | 0.15 | air |  |
| 21 | 97.843 | 3.58 | 1.84666 / 23.8 | element 11 |
| 22 | -57.175 | 1.5 | 1.7725 / 49.6 | element 12 |
| 23 | 25.819 | 8.42 | air |  |
| 24 | -34.289 | 1.5 | 1.7725 / 49.6 | element 13 |
| 25 | -117.034 | 0.44 | air |  |
| 26 | 56.461 | 11.42 | 1.51633 / 64.1 | element 14 |
| 27 | -17.994 | 1.8 | 1.48749 / 70.2 | element 15 |
| 28 | -70.708 | 70.1264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -14.40392 | 4.99532E-09 | -1.82198E-11 | 3.1595E-15 | -2.18706E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07164544-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
