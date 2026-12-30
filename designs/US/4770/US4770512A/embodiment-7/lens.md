# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-7
- source: US4770512A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio wide-angle
photographic lens system". It has 10 elements and one aspheric surface. The focal length is 100 mm
at f/1.4, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.0631 | 8.888 | 1.60311 / 60.7 | element 1 |
| 2 | 75.318 | 45.6606 | air |  |
| 3 | -1379.1765 | 14.362 | 1.54771 / 62.83 | element 2 |
| 4 | -219.4714 | 3.5468 | air |  |
| 5 | 598.1856 | 5.2636 | 1.58904 / 53.2 | element 3 |
| 6 | 126.0424 | 37.4837 | air |  |
| 7 | 96.511 | 11.1975 | 1.816 / 46.62 | element 4 |
| 8 | 144.357 | 7.5869 | air |  |
| 9 | 130.519 | 20.3422 | 1.816 / 46.62 | element 5 |
| 10 | -206.9942 | 0.8684 | air |  |
| 11 | -502.77 | 5.0635 | 1.63854 / 55.38 | element 6 |
| 12 | 116.9654 | 11.6916 | air |  |
| 13 | infinity | 17.5876 | air | stop |
| 14 | -72.6506 | 9.4994 | 1.51742 / 52.41 | element 7 |
| 15 | -90.6333 | 10.2639 | air | asphere |
| 16 | -69.3864 | 5.9412 | 1.84666 / 23.88 | element 8 |
| 17 | 314.2332 | 25.2397 | 1.7725 / 49.66 | element 9 |
| 18 | -82.6406 | 0.345 | air |  |
| 19 | 2969.0568 | 16.9676 | 1.816 / 46.62 | element 10 |
| 20 | -120.853 | 130.690745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 9.0512E-07 | 3.1877E-10 | -1.399E-13 | 4.9195E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -941.954 | mm | 7.54 | printed | lens table of Embodiment 7 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -282.307 | mm | 2.26 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- For near objects (magnification 1/6.8) the space after surface 8 becomes 0.704 mm.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- For near objects (magnification 1/6.8) the space after surface 8 becomes 0.704 mm.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
