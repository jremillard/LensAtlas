# Projection lens with an image inside, 22 elements, 1 mm, f/2.01

- lens: US10451854B2/example-2
- source: US10451854B2
- example: Example 2, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.01
- half_field_deg: 66.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 22 elements with 4 aspheric
surfaces. The focal length is 1 mm at f/2.01, with a half field of 66.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.4405 | 0.782 | 1.491 / 57.58 | asphere |
| 2 | 17.7064 | 1.3307 | air | asphere |
| 3 | 12.3995 | 0.512 | 1.6968 / 55.53 |  |
| 4 | 5.8474 | 1.8914 | air |  |
| 5 | 17.8585 | 0.3736 | 1.90366 / 31.31 |  |
| 6 | 4.2588 | 2.7441 | air |  |
| 7 | -9.7681 | 0.2771 | 1.62041 / 60.29 |  |
| 8 | 8.5571 | 2.6113 | air |  |
| 9 | -33.3349 | 0.2961 | 1.72047 / 34.71 |  |
| 10 | 7.196 | 1.6544 | 1.7725 / 49.60 |  |
| 11 | -18.4217 | 3.4806 | air |  |
| 12 | 464.2384 | 1.1394 | 1.60342 / 38.03 |  |
| 13 | -10.4453 | 0.1622 | air |  |
| 14 | 14.1446 | 0.7349 | 1.65412 / 39.68 |  |
| 15 | 75.8432 | 9.185 | air |  |
| 16 | 21.1025 | 1.1432 | 1.497 / 81.61 |  |
| 17 | -19.9429 | 0.0585 | air |  |
| 18 | 20.3186 | 1.9942 | 1.58913 / 61.13 |  |
| 19 | -7.2687 | 0.3242 | 1.84666 / 23.78 |  |
| 20 | 6.2264 | 3.0602 | 1.497 / 81.61 |  |
| 21 | -9.1914 | 3.8812 | air |  |
| 22 | -4.8098 | 0.782 | 1.53158 / 55.08 | asphere |
| 23 | -3.9102 | 0.0586 | air | asphere |
| 24 | 26.1899 | 1.0628 | 1.80518 / 25.46 |  |
| 25 | -42.581 | 9.5914 | air |  |
| 26 | -39.1017 | 1.4214 | 1.80518 / 25.46 |  |
| 27 | -12.5575 | 20.8672 | air |  |
| 28 | 74.8075 | 0.3183 | 1.8061 / 33.27 |  |
| 29 | 14.4744 | 0.8662 | air |  |
| 30 | -20.4166 | 0.6343 | 1.834 / 37.16 |  |
| 31 | -10.9626 | 0.5978 | air |  |
| 32 | 8.8399 | 1.4285 | 1.59282 / 68.62 |  |
| 33 | -52.3864 | 5.6031 | air |  |
| 34 | infinity | 3.513 | air | stop |
| 35 | -5.3098 | 0.216 | 1.76182 / 26.52 |  |
| 36 | 6.3867 | 1.2171 | 1.497 / 81.61 |  |
| 37 | -7.0387 | 0.0057 | air |  |
| 38 | 24.3776 | 0.7938 | 1.497 / 81.61 |  |
| 39 | -11.2764 | 2.8425 | air |  |
| 40 | 356.1866 | 1.0854 | 1.89286 / 20.36 |  |
| 41 | -9.0726 | 3.5191 | air |  |
| 42 | infinity | 4.8877 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 0.0037 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.62865906 | -1.31434131E-03 | 3.13029606E-03 | -8.6008484E-04 | 1.14981254E-04 | 3.01391764E-06 | -2.96308278E-06 | 1.91694185E-07 | 3.48603403E-08 | -4.49381221E-09 | -1.14009677E-10 | 3.74325909E-11 | -7.69902407E-13 | -1.09734529E-13 | 4.68160462E-15 |
| 2 | -15.4702801 | 1.39603127E-02 | -2.12309352E-02 | 2.16852752E-02 | -1.54446658E-02 | 7.69599637E-03 | -2.72191549E-03 | 6.97174741E-04 | -1.3093501E-04 | 1.80491937E-05 | -1.80490076E-06 | 1.27322449E-07 | -6.00276672E-09 | 1.69638103E-10 | -2.17213913E-12 |
| 22 | -4.70989034 | -1.9534129E-02 | 2.18564697E-02 | -3.09485795E-03 | -9.23843964E-03 | 7.86708986E-03 | -2.8404298E-03 | 4.23047287E-04 | 2.19287055E-05 | -1.21477084E-05 | -1.02013594E-06 | 7.83083287E-07 | -1.19550733E-07 | 8.26620344E-09 | -2.51445531E-10 |
| 23 | -3.30676889 | -2.11971082E-02 | 2.77007396E-02 | -1.20307077E-02 | 2.26736247E-03 | 6.46348628E-05 | 2.31858087E-05 | -5.63516243E-05 | 9.14837295E-06 | 1.62258593E-06 | -2.73924227E-07 | -6.59117382E-08 | 5.10996258E-09 | 2.37086884E-09 | -2.59368226E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent places flat mirrors ("optical path bending means") between two of the lens groups. They
  are left out here; the two distances before and behind each mirror are added.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
