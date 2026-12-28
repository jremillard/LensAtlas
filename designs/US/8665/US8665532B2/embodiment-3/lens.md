# Zoom lens, 11 elements, 5.181 to 38.939 mm, f/3.4 to 6.12

- lens: US8665532B2/embodiment-3
- source: US8665532B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.181 to 38.939
- f_number: 3.4 to 6.12
- half_field_deg: 39.73 to 5.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.181 to 38.939 mm at f/3.4 to 6.12,
with a half field of 39.73 to 5.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1815 | 3.40302 | 39.7253 | 0.3 | 14.4163 | 5.5987 | 1.9885 | 0.596964 |
| 2 | 14.2154 | 4.33636 | 15.5496 | 7.2154 | 4.2071 | 6.7856 | 5.7136 | 0.562644 |
| 3 | 38.9393 | 6.12376 | 5.6096 | 14.5362 | 0.6423 | 16.3276 | 2.7558 | 0.482604 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.326 | 0.5 | 2.00272 / 19.3 | element 1 |
| 2 | 11.7308 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.7308 | 3.2082 | 1.72342 / 38 | element 3 |
| 4 | 158.2828 | d4 | air |  |
| 5 | 87.3688 | 0.3 | 1.8047 / 41 | element 4 |
| 6 | 5.587 | 2.6716 | air | asphere |
| 7 | -26.1012 | 0.4 | 1.72916 / 54.7 | element 5 |
| 8 | 18.9914 | 0.15 | air |  |
| 9 | 10.7987 | 1.0279 | 2.00272 / 19.3 | element 6 |
| 10 | 33.4411 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 5.5326 | 1.8186 | 1.51845 / 70 | element 7, asphere |
| 13 | -14.3449 | 0.15 | air | asphere |
| 14 | 5.141 | 1.9932 | 1.6727 / 32.2 | element 8 |
| 15 | -21.1476 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -21.1476 | 0.3 | 1.84666 / 23.8 | element 10 |
| 17 | 3.5378 | d17 | air |  |
| 18 | 10.6239 | 1.9857 | 1.52996 / 55.8 | element 11, asphere |
| 19 | -100 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.50057E-05 | -2.66662E-05 | 6.89778E-06 | -6.99029E-07 | 3.29899E-08 | -5.88238E-10 |
| 12 | 1.21628 | -1.04113E-03 | 4.61226E-05 | 2.66828E-06 | -7.06023E-06 | 1.78318E-06 | -1.28262E-07 |
| 13 | 0 | 9.97876E-04 | 2.29302E-05 | 5.89349E-05 | -2.25235E-05 | 4.06752E-06 | -2.5106E-07 |
| 18 | 0 | -4.76344E-04 | 4.20634E-05 | -4.94466E-06 | 3.54004E-07 | -1.83982E-08 | 3.51067E-10 |
| 19 | 0 | -2.96228E-04 | -2.32396E-05 | 2.63333E-06 | -1.45674E-07 | -1.35053E-09 | 1.23193E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1815 | mm | 0.0207 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59705 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7253 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 14.2154 | mm | 0.0569 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.56284 | mm | 0.00711 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5496 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 38.9393 | mm | 0.156 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48333 | mm | 0.0195 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.6096 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
