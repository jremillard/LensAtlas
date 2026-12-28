# Zoom lens, 10 elements, 3.83 to 25.739 mm, f/4.12 to 6.25

- lens: US8964302B2/example-6
- source: US8964302B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.83 to 25.739
- f_number: 4.12 to 6.25
- half_field_deg: 45.25 to 8.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having zoom lens". It
has 10 elements and 12 aspheric surfaces. The focal length is 3.83 to 25.739 mm at f/4.12 to 6.25,
with a half field of 45.25 to 8.3 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.83 | 4.116 | 45.25 | 0.5 | 8.9 | 8.65 | 3.284 | 1.058 |
| 2 | 10.06 | 4.964 | 20.4 | 3.918 | 5.482 | 3.037 | 4.37 | 5.584 |
| 3 | 25.739 | 6.253 | 8.3 | 8.7 | 0.7 | 0.7 | 4.547 | 7.745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.473 | 0.45 | 2.00069 / 25.46 | element 1 |
| 2 | 9.32 | 2.2 | air |  |
| 3 | infinity | 8.2 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.695 | 2.97 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -11.446 | d6 | air | asphere |
| 7 | -10.644 | 0.55 | 1.75501 / 51.16 | element 3, asphere |
| 8 | 3.633 | 0.922 | air | asphere |
| 9 | 6.947 | 1.693 | 1.63493 / 23.9 | element 4, asphere |
| 10 | -47.491 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 5.812 | 2.634 | 1.4971 / 81.56 | element 5, asphere |
| 13 | -10.8 | 2.129 | air | asphere |
| 14 | 76.902 | 0.4 | 1.883 / 40.76 | element 6 |
| 15 | 4.556 | 2.914 | 1.497 / 81.61 | element 7 |
| 16 | -9.015 | d16 | air |  |
| 17 | -23.315 | 0.5 | 1.83441 / 37.28 | element 8, asphere |
| 18 | 9.144 | d18 | air | asphere |
| 19 | 30.76 | 2.997 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -6.197 | 0.4 | air | asphere |
| 21 | -18 | 0.7 | 1.94595 / 17.98 | element 10 |
| 22 | -44.062 | 1.378 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.7949E-04 | -2.381E-06 | 9.4545E-08 | -1.7142E-09 |
| 6 | 0 | 1.7739E-04 | -2.1285E-06 | 9.6717E-08 | -1.5927E-09 |
| 7 | 0 | -3.2747E-04 | 2.1026E-04 | -1.8754E-05 | 4.9287E-07 |
| 8 | 0 | -6.2319E-03 | 2.2049E-04 | 2.3247E-05 | -3.2134E-06 |
| 9 | 0 | -3.6001E-03 | -1.3364E-04 | 3.8108E-05 | -9.4058E-07 |
| 10 | 0 | -1.5782E-03 | -1.0797E-04 | 6.8834E-06 | 4.4505E-08 |
| 12 | 0 | -5.8267E-04 | -3.6553E-06 | -1.1809E-06 | 5.098E-08 |
| 13 | 0 | 7.8329E-04 | -8.7977E-06 | -7.6279E-07 | 5.9016E-08 |
| 17 | 0 | 1.3864E-03 | -5.101E-04 | 4.4734E-05 | 0 |
| 18 | 0 | 2.1483E-03 | -5.2642E-04 | 4.6063E-05 | 0 |
| 19 | 0 | 9.5064E-04 | -2.0628E-05 | 2.5883E-06 | -8.7695E-08 |
| 20 | 0 | 2.307E-03 | -8.7741E-05 | 6.6826E-06 | -1.75E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.83 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.9072 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.25 deg, position 1 | 3.28 | mm | 0.0656 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.06 | mm | 0.0402 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.9068 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 25.739 | mm | 0.103 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.9042 | mm | 0.0129 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 2.91811): printed FB equals the air-converted tabulated
  spaces; the paraxial focus from the rounded data differs by about 0.015 at tele.
