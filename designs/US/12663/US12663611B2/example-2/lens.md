# Camera lens, 18 elements, 102 mm, f/2.87

- lens: US12663611B2/example-2
- source: US12663611B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102
- f_number: 2.87
- half_field_deg: 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 18 elements and 2 aspheric surfaces. The focal length is
102 mm at f/2.87, with a half field of 12.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.362 | 5.3 | 1.6968 / 55.52 | element 1 |
| 2 | -109.7468 | 8.2 | air |  |
| 3 | -46.1075 | 1 | 1.84666 / 23.8 | element 2 |
| 4 | 26.5543 | 7.524 | 1.92286 / 20.88 | element 3 |
| 5 | -145.9538 | 0.887 | air |  |
| 6 | -339.5091 | 4.12 | 1.59319 / 67.9 | element 4, asphere |
| 7 | -38.3498 | 1 | 1.71736 / 29.57 | element 5 |
| 8 | 49.2404 | 6.944 | 1.804 / 46.6 | element 6 |
| 9 | -43.5214 | 2 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 219.1588 | 1 | 1.834 / 37.18 | element 7 |
| 12 | 26.1206 | 3.581 | air |  |
| 13 | -165.9036 | 1 | 1.6516 / 58.62 | element 8 |
| 14 | 62.1595 | 0.2 | air |  |
| 15 | 42.0615 | 2.965 | 1.94594 / 17.98 | element 9 |
| 16 | 156.1083 | 29.363 | air |  |
| 17 | 51.1323 | 1 | 1.94594 / 17.98 | element 10, asphere |
| 18 | 29.4695 | 7 | 1.816 / 46.59 | element 11 |
| 19 | -100.5432 | 2 | air |  |
| 20 | 202.927 | 1 | 1.59349 / 67 | element 12 |
| 21 | 67.0793 | 2.32 | air |  |
| 22 | 372.03 | 1 | 1.816 / 46.59 | element 13 |
| 23 | 22.8082 | 4.271 | 1.94594 / 17.98 | element 14 |
| 24 | 30.7973 | 2 | air |  |
| 25 | 32.4194 | 2.177 | 2.00069 / 25.46 | element 15 |
| 26 | 20.5772 | 10.299 | 1.834 / 37.18 | element 16 |
| 27 | -230.0301 | 2.427 | air |  |
| 28 | -48.5548 | 1 | 1.84666 / 23.8 | element 17 |
| 29 | -1535.4051 | 0.2 | air |  |
| 30 | 80.9334 | 2.419 | 1.816 / 46.59 | element 18 |
| 31 | 147.0046 | 33.259264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.87404E-06 | -2.70092E-09 | 2.4029E-12 | -5.67289E-15 |
| 17 | 0 | 2.80605E-07 | 3.18648E-09 | 2.4029E-12 | 4.66027E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102 | mm | 0.408 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.258 | mm | 0.133 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.21 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A8 of
  surface 17 is printed with the same digits as A8 of surface 6, probably a copying mistake. About
  -2.4E-11 would fit.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 20.9811): printed Ymax 21.6 is the nominal frame half
  diagonal; the correctly transcribed table gives a 20.98 mm chief-ray height at 2w/2=12.21 (about
  -4.9% distortion).
