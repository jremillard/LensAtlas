# Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89

- lens: US7126759B2/example-5
- source: US7126759B2
- example: Example 5, table 5 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 52.7
- f_number: 2.89
- half_field_deg: 41.65 to 15.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.55 to 52.7 mm at f/2.89, with a half field of 41.65 to
15.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.65 | 42.3175 | 1.35 | 19.8298 | 38.59993 |
| 2 | 31.43 | 2.89 | 25.02 | 14.6473 | 13.2558 | 14.0455 | 42.74867 |
| 3 | 52.7 | 2.89 | 15.58 | 1.75 | 26.8816 | 5.7725 | 51.92616 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8329 | 2.5 | 1.744429 / 49.55 | element 1 |
| 2 | 23.7109 | 22.4287 | air | asphere |
| 3 | -58.4517 | 1.3 | 1.518601 / 69.98 | element 2 |
| 4 | 70.0469 | 2.9936 | 1.80518 / 25.43 | element 3 |
| 5 | 243.9094 | d5 | air |  |
| 6 | 140.0441 | 3.4072 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -118.9794 | 0.1 | air |  |
| 8 | 124.693 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 34.203 | 5.1696 | 1.618 / 63.38 | element 6 |
| 10 | -189.4107 | 4.8624 | air |  |
| 11 | 53.9597 | 5.3 | 1.739929 / 49.25 | element 7, asphere |
| 12 | -211.88 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 172.5088 | 4 | 1.84666 / 23.78 | element 8 |
| 15 | -28.2347 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 89.6343 | 1.9 | air |  |
| 17 | -39.5906 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 99.5109 | d18 | air |  |
| 19 | -134.6632 | 2.9801 | 1.49782 / 82.52 | element 11 |
| 20 | -28.2015 | 0.1 | air |  |
| 21 | 217.9857 | 4.0048 | 1.618 / 63.38 | element 12 |
| 22 | -73.2014 | 0.1 | air |  |
| 23 | 52.8039 | 5.0164 | 1.49782 / 82.52 | element 13 |
| 24 | -32.8433 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -316.9872 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.4061E-06 | -5.8929E-11 | 1.1253E-11 | -1.8542E-14 | 1.3297E-17 |
| 6 | 0 | -1.929E-06 | 2.7118E-10 | 2.5089E-12 | 0 | 0 |
| 11 | 0 | 1.5661E-06 | -1.5382E-10 | -4.1712E-13 | -6.2541E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 5, table 5 in text.md |
| f_2 | focal length | position 2 | 31.43 | mm | 0.126 | printed | Example 5, table 5 in text.md |
| f_3 | focal length | position 3 | 52.7 | mm | 0.211 | printed | Example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
