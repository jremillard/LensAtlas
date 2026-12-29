# Zoom lens, 16 elements, 10 to 12.6 mm, f/1.73 to 1.91

- lens: US9250427B2/example-2
- source: US9250427B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 10 to 12.6
- f_number: 1.73 to 1.91
- half_field_deg: 48 to 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 16 elements and 4 aspheric surfaces. The focal length is 10 to 12.6 mm at f/1.73
to 1.91, with a half field of 48 to 41.5 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d8 | d10 | d14 | d17 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.73 | 48 | infinity | 8.3717 | 6.8213 | 15.4062 | 10.8283 | 8.381 | 0.5071 | 0.001021 |
| 2 | 12.87 | 1.91 | 40.9 | infinity | 8.3717 | 6.8213 | 4.9622 | 17.3326 | 1.5298 | 11.298 | 0.001904 |
| 3 | 9.91 | 1.73 | 48.3 | 1300 | 7.4617 | 4.6938 | 18.5837 | 10.8283 | 8.381 | 0.5071 | 0.001015 |
| 4 | 12.76 | 1.91 | 41.2 | 1300 | 7.4617 | 4.6938 | 8.1397 | 17.3326 | 1.5298 | 11.298 | 0.001895 |
| 5 | 9.79 | 1.73 | 48.6 | 480 | 6.0844 | 1.3844 | 23.4931 | 10.8283 | 8.381 | 0.5071 | 0.00101 |
| 6 | 12.6 | 1.91 | 41.5 | 480 | 6.0844 | 1.3844 | 13.0491 | 17.3326 | 1.5298 | 11.298 | 0.001886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 374.6965 | 6.8961 | 1.491 / 57.56 | element 1, asphere |
| 2 | 57.3032 | 15.8252 | air | asphere |
| 3 | 271.8534 | 2.3325 | 1.79952 / 42.22 | element 2 |
| 4 | 23.3211 | 13.3559 | air |  |
| 5 | -57.7555 | 1.6834 | 1.48749 / 70.23 | element 3 |
| 6 | 50.2088 | d6 | air |  |
| 7 | 155.6179 | 5.3635 | 1.834 / 37.16 | element 4 |
| 8 | -80.811 | d8 | air |  |
| 9 | 79.8254 | 3.8537 | 1.491 / 57.56 | element 5, asphere |
| 10 | 41.5082 | d10 | air | asphere |
| 11 | 52.2743 | 6.0745 | 1.713 / 53.87 | element 6 |
| 12 | -151.4328 | 0.7136 | air |  |
| 13 | 52.577 | 3.5403 | 1.76182 / 26.52 | element 7 |
| 14 | 139.8193 | d14 | air |  |
| 15 | -84.2803 | 1.4299 | 1.713 / 53.87 | element 8 |
| 16 | 24.7437 | 3.7486 | 1.48749 / 70.23 | element 9 |
| 17 | -79.9426 | d17 | air |  |
| 18 | 49.7453 | 1.1561 | 1.72825 / 28.46 | element 10 |
| 19 | 24.4319 | 0.7401 | air |  |
| 20 | 42.7258 | 6.0939 | 1.48749 / 70.23 | element 11 |
| 21 | -14.8103 | 1.4806 | 1.834 / 37.16 | element 12 |
| 22 | -65.8908 | 1.6083 | air |  |
| 23 | -46.5271 | 1.5313 | 1.834 / 37.16 | element 13 |
| 24 | 95.0033 | 5.0693 | 1.497 / 81.54 | element 14 |
| 25 | -28.7469 | 0.2028 | air |  |
| 26 | 110.307 | 7.3966 | 1.497 / 81.54 | element 15 |
| 27 | -27.0432 | d27 | air |  |
| 28 | 52.389 | 4.3139 | 1.7859 / 44.2 | element 16 |
| 29 | -357.7293 | 13.1155 | air |  |
| 30 | infinity | 25.8602 | 1.51633 / 64.14 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.3014053E-06 | -5.8023678E-09 | 4.4850996E-12 | -2.407383E-15 | 8.0989916E-19 | -1.1439015E-22 |
| 2 | 0 | 3.5956698E-06 | -3.9014465E-09 | -2.9119367E-12 | 4.8716622E-15 | -2.3572798E-18 | 4.027868E-22 |
| 9 | -0.10976782 | -2.5784823E-05 | 3.0034013E-08 | -2.6876778E-11 | 5.4863752E-14 | -6.7977724E-17 | 0 |
| 10 | 0.0100648 | -2.7456855E-05 | 2.9923015E-08 | -1.2625903E-11 | 7.8697155E-15 | -2.8033384E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.87 | mm | 0.0515 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.91 | mm | 0.0396 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 12.76 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 9.79 | mm | 0.0392 | printed | TABLE-US-00005 or the text next to it |
| f_6 | focal length | position 6 | 12.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- Positions 1-2 are for projection distance infinity, 3-4 for 1300 and 5-6 for 480 (projection
  distance taken from surface 1, in the units normalized to f = 10).
