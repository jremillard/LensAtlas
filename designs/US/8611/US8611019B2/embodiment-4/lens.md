# Zoom lens, 9 elements, 14.49 to 40.529 mm, f/3.64 to 5.82

- lens: US8611019B2/embodiment-4
- source: US8611019B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.529
- f_number: 3.64 to 5.82
- half_field_deg: 40.35 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.529 mm at f/3.64 to 5.82, with a half field of 40.35 to 14.88 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4899 | 3.64004 | 40.3526 | 21.4239 | 2.0144 | 5.7092 | 14.198211 |
| 2 | 24.2336 | 5.61613 | 24.4577 | 8.2687 | 6.229 | 6.6757 | 14.197631 |
| 3 | 40.5291 | 5.82422 | 14.8756 | 0.6 | 12.6219 | 9.1861 | 14.195518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1079 | 0.8 | 1.91082 / 35.2 | element 1 |
| 2 | 9.8307 | 5.7642 | air |  |
| 3 | -23.4985 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 29.9327 | 1.4464 | 1.94595 / 18 | element 3 |
| 6 | 87.0619 | d6 | air |  |
| 7 | 12.4244 | 2.0556 | 1.772 / 50 | element 4, asphere |
| 8 | -232.6356 | 1 | air | asphere |
| 9 | infinity | 2.2283 | air | stop |
| 10 | 39.1913 | 1.283 | 1.8061 / 33.3 | element 5 |
| 11 | 6.946 | 2.5666 | 1.497 / 81.6 | element 6 |
| 12 | -30.5482 | 1.5 | air |  |
| 13 | 47.9863 | 1.2445 | 1.53172 / 48.8 | element 7 |
| 14 | -148.9492 | d14 | air |  |
| 15 | -92.8234 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 14.2131 | d16 | air | asphere |
| 17 | 32.7215 | 3.3838 | 1.81 / 41 | element 9, asphere |
| 18 | -83.6825 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.36274E-05 | -2.97914E-06 | 4.24574E-08 | -3.45614E-10 | 0 | 0 |
| 4 | 0 | 3.22844E-05 | -2.92524E-06 | 3.72841E-08 | -2.86615E-10 | 0 | 0 |
| 7 | 0 | -3.64171E-05 | 1.17125E-06 | -5.11644E-08 | 6.47474E-10 | 0 | 0 |
| 8 | 0 | 3.56699E-05 | 8.76431E-07 | -4.54003E-08 | 6.18027E-10 | 0 | 0 |
| 15 | 0 | 1E-04 | -7.29148E-06 | 1.52867E-07 | 4.21601E-10 | 0 | 0 |
| 16 | 0 | 1.00598E-04 | -6.20263E-06 | 8.49849E-08 | 9.0989E-10 | 0 | 0 |
| 17 | 0 | -5.89473E-05 | 1.0336E-06 | -1.20406E-08 | 1.35577E-10 | -1.40443E-12 | 4.56988E-15 |
| 18 | 0 | -6.36352E-05 | 5.31488E-07 | -2.73313E-09 | 6.85924E-11 | -1.1868E-12 | 4.16333E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4899 | mm | 0.058 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19884 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3526 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 24.2336 | mm | 0.0969 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.19872 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.5291 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.1977 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
