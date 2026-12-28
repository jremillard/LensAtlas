# Zoom lens, 15 elements, 9.05 to 42.62 mm, f/2.83 to 5.64

- lens: US7755844B2/embodiment-7
- source: US7755844B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 9.05 to 42.62
- f_number: 2.83 to 5.64
- half_field_deg: 44.88 to 11.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 15
elements and 3 aspheric surfaces. The focal length is 9.05 to 42.62 mm at f/2.83 to 5.64, with a
half field of 44.88 to 11.18 degrees. The table gives 4 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d19 | d24 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.05 | 2.83 | 44.88 | 1.3 | 18.9195 | 3.9807 | 2.5 | 0.48555 |
| 2 | 22.4 | 4.08 | 20.6 | 12.3036 | 6.1037 | 2.4112 | 17.6487 | 0.482234 |
| 3 | 34 | 4.96 | 13.89 | 18.6313 | 2.9808 | 1.9273 | 27.8723 | 0.481511 |
| 4 | 42.62 | 5.64 | 11.18 | 20.8845 | 1.553 | 1.6912 | 35.6432 | 0.481916 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.4533 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 29.0069 | 5.5 | 1.48749 / 70.23 | element 2 |
| 3 | 489.4798 | d3 | air |  |
| 4 | 89.0331 | 1 | 1.80139 / 45.45 | element 3 |
| 5 | 9.6169 | 4.5 | air | asphere |
| 6 | -67.8578 | 0.85 | 1.7725 / 49.6 | element 4 |
| 7 | 18.0501 | 0.16 | air |  |
| 8 | 17.4015 | 3.26 | 1.8081 / 22.76 | element 5 |
| 9 | -81.8064 | 1.32 | air |  |
| 10 | -18.6515 | 0.85 | 1.755 / 52.32 | element 6 |
| 11 | -27.9049 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 17.411 | 2.2 | 1.618 / 63.33 | element 7 |
| 14 | -31.1768 | 0.81 | air |  |
| 15 | 192.8475 | 2.25 | 1.497 / 81.54 | element 8 |
| 16 | -11.1665 | 0.8 | 1.883 / 40.76 | element 9 |
| 17 | -92.2409 | 1.75 | air |  |
| 18 | -8.9137 | 0.94 | 1.80139 / 45.45 | element 10 |
| 19 | -11.8427 | d19 | air | asphere |
| 20 | 39.0489 | 2.55 | 1.61881 / 63.85 | element 11 |
| 21 | -14.9553 | 0.5 | air | asphere |
| 22 | 15.4273 | 3.12 | 1.603 / 65.44 | element 12 |
| 23 | -20.0198 | 0.83 | 1.7725 / 49.6 | element 13 |
| 24 | 12.7347 | d24 | air |  |
| 25 | 27.06 | 2.64 | 1.497 / 81.54 | element 14 |
| 26 | 3898.5057 | 1.05 | air |  |
| 27 | 572.0621 | 0.85 | 1.7432 / 49.34 | element 15 |
| 28 | 65.733 | 7.83 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.232 | 1.0761E-04 | 1.7701E-07 | -8.8827E-10 | 2.5485E-11 |
| 19 | -0.9063 | -1.7276E-04 | -1.3855E-06 | -5.9996E-10 | -1.0375E-10 |
| 21 | 1.4717 | 1.9998E-04 | 7.3189E-07 | -7.8792E-10 | 6.2713E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.05 | mm | 0.0362 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.88 deg, position 1 | 8.5 | mm | 0.17 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 22.4 | mm | 0.0896 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4999 | mm | 0.0112 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.6 deg, position 2 | 8.5 | mm | 0.17 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4999 | mm | 0.017 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.89 deg, position 3 | 8.5 | mm | 0.17 | printed | TABLE-US-00025 or the text next to it |
| f_4 | focal length | position 4 | 42.62 | mm | 0.17 | printed | TABLE-US-00025 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.4999 | mm | 0.0213 | printed | TABLE-US-00025 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 11.18 deg, position 4 | 8.5 | mm | 0.17 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_2` (calculated 0.482234), `bf_3` (calculated 0.481511): printed Bf 0.5;
  the paraxial focus of the rounded data is 0.482.
