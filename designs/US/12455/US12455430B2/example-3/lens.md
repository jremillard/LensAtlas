# Camera lens, 14 elements, 51.6 mm, f/1.86

- lens: US12455430B2/example-3
- source: US12455430B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.86
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 14 elements and 2 aspheric surfaces. The focal length is 51.6
mm at f/1.86, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.62202 | 1.8 | 1.95375 / 32.3 | element 1 |
| 2 | 62.41759 | 5 | 1.84666 / 23.8 | element 2 |
| 3 | -281.93425 | 0.654 | air |  |
| 4 | -167.37782 | 5.5 | 1.59319 / 67.9 | element 3 |
| 5 | -40.10469 | 0.476 | air |  |
| 6 | infinity | 0 | air |  |
| 7 | 39.95627 | 0.1 | 1.56093 / 36.6 | element 4, asphere |
| 8 | 41.35117 | 6 | 1.83481 / 42.7 | element 5 |
| 9 | -308.32218 | 0.2 | air |  |
| 10 | 32.49687 | 8.5 | 1.49782 / 82.6 | element 6 |
| 11 | -50.34522 | 1.5 | 1.58144 / 41 | element 7 |
| 12 | 20.84633 | 5.4 | air |  |
| 13 | infinity | 11.043 | air | stop |
| 14 | infinity | 3.1 | air |  |
| 15 | -19.87542 | 1.1 | 1.6727 / 32.2 | element 8 |
| 16 | -102.49215 | 0.2 | air |  |
| 17 | 349.06334 | 4.8 | 1.755 / 52.3 | element 9 |
| 18 | -33.68733 | 0.1 | 1.56093 / 36.6 | element 10 |
| 19 | -30.204 | 1.7 | air | asphere |
| 20 | -294.17915 | 6.9 | 1.49782 / 82.6 | element 11 |
| 21 | -26.73936 | 3 | air |  |
| 22 | -208.87897 | 3.5 | 2.00069 / 25.5 | element 12 |
| 23 | -59.64897 | 4.172 | air |  |
| 24 | -45.02223 | 2 | 1.62004 / 36.4 | element 13 |
| 25 | -133.33333 | 2.419 | air |  |
| 26 | -45 | 2 | 1.62004 / 36.4 | element 14 |
| 27 | 224.57692 | 11.236 | air |  |
| 28 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | -1.1714E-06 | 4.04242E-10 |
| 19 | 0 | 1.13379E-05 | 1.62636E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 13.826 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the index of surface 22 is 2.00069; the patent prints 2.0069.
  US12386162B2 prints the same lens with 2.00069. Only then do the printed focal length 51.6 and
  back focus 13.826 come out (51.600 and 13.836 instead of 51.494 and 13.798).
