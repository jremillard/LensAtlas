# Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99

- lens: US10247927B2/example-4
- source: US10247927B2
- example: Example 4, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.03 to 5.53
- f_number: 1.99
- half_field_deg: 70.8 to 69.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus". It has 22 elements with 6 aspheric surfaces. The focal
length is 5.03 to 5.53 mm at f/1.99, with a half field of 70.8 to 69.1 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d27 | d29 | d38 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03 | 1.99 | 70.8 | 8.52 | 34.5 | 11.42 | 5.550243 |
| 2 | 5.53 | 1.99 | 69.1 | 0.5 | 39.72 | 14.23 | 5.547664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.5543 | 3.5991 | 1.491 / 57.58 | asphere |
| 2 | -143.5304 | 2.9464 | air | asphere |
| 3 | 70.6817 | 2.8992 | 1.7645 / 49.10 |  |
| 4 | 34.9297 | 11.0329 | air |  |
| 5 | 96.3367 | 2.1 | 1.834 / 37.16 |  |
| 6 | 24.2679 | 12.2389 | air |  |
| 7 | -365.6907 | 1.6002 | 1.762 / 40.10 |  |
| 8 | 32.5829 | 10.4612 | air |  |
| 9 | 92.9954 | 5.1262 | 1.491 / 57.58 | asphere |
| 10 | 69.794 | 8.4631 | air | asphere |
| 11 | 678.7665 | 9.884 | 1.74077 / 27.76 |  |
| 12 | -111.0459 | 1.001 | air |  |
| 13 | 577.1719 | 6.9729 | 1.72047 / 34.71 |  |
| 14 | -54.8306 | 52.9716 | air |  |
| 15 | 50.1031 | 8.6795 | 1.53775 / 74.70 |  |
| 16 | -59.4614 | 1.9797 | air |  |
| 17 | 69.1288 | 12.5312 | 1.55352 / 71.72 |  |
| 18 | -29.2409 | 2.18 | 1.80518 / 25.42 |  |
| 19 | 24.7051 | 9.9491 | 1.497 / 81.54 |  |
| 20 | -86.0849 | 12.5078 | air |  |
| 21 | -63.8942 | 6 | 1.491 / 57.58 | asphere |
| 22 | -47.8402 | 1.3763 | air | asphere |
| 23 | 61.6868 | 8.18 | 1.84666 / 23.78 |  |
| 24 | -145.0029 | 81.1441 | air |  |
| 25 | -137.1892 | 2.9994 | 1.80518 / 25.42 |  |
| 26 | 97.1982 | 16.0485 | 1.58144 / 40.89 |  |
| 27 | -51.3549 | d27 | air |  |
| 28 | 89.3315 | 8.5106 | 1.79952 / 42.22 |  |
| 29 | -199.0812 | d29 | air |  |
| 30 | 25.2642 | 4.9641 | 1.83481 / 42.72 |  |
| 31 | 147.6741 | 1.2889 | air |  |
| 32 | 212.6799 | 1.3347 | 1.74 / 28.30 |  |
| 33 | 17.7524 | 10.6876 | air |  |
| 34 | -21.6647 | 2.6895 | 1.84666 / 23.78 |  |
| 35 | 87.4146 | 7.6182 | 1.53775 / 74.70 |  |
| 36 | -31.9993 | 2.3044 | air |  |
| 37 | 301.1198 | 6.2403 | 1.53775 / 74.70 |  |
| 38 | -32.9713 | d38 | air |  |
| 39 | 68.9352 | 5.6336 | 1.89286 / 20.36 |  |
| 40 | -235.4227 | 16 | air |  |
| 41 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2640162 | 5.3061722E-04 | 2.0369002E-05 | -1.6527451E-06 | 2.8887773E-08 | 6.2350969E-10 | -3.0247136E-11 | 1.1421362E-13 | 1.3578161E-14 | -2.2447677E-16 | -1.8977048E-18 | 7.5253715E-20 | -2.5787284E-22 | -8.1128352E-24 | 6.6878032E-26 | 0 |
| 2 | -8.3365099 | 9.0621521E-04 | -1.6562035E-04 | 3.4650488E-05 | -4.9207893E-06 | 4.8565327E-07 | -3.4092899E-08 | 1.7345319E-09 | -6.4706067E-11 | 1.7714618E-12 | -3.5176297E-14 | 4.9272727E-16 | -4.6134183E-18 | 2.590146E-20 | -6.5925358E-23 | 0 |
| 9 | 0 | -2.5081805E-20 | -4.7075284E-05 | 1.6708557E-06 | 1.9774716E-07 | -1.8219486E-08 | -1.8790834E-10 | 6.406001E-11 | -1.022182E-12 | -7.4466722E-14 | 2.0827787E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -3.5119979E-20 | -3.392576E-05 | 2.1679638E-06 | 5.460957E-08 | -1.2724556E-08 | 2.5233532E-10 | 2.7689601E-11 | -9.7768428E-13 | -1.9182451E-14 | 8.4663049E-16 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | 2.0844424E-20 | 3.7282001E-05 | -9.4089621E-07 | -3.4011984E-07 | 1.741904E-08 | 1.3836119E-09 | -1.1582117E-10 | -3.0636255E-12 | 3.921731E-13 | 2.1020871E-15 | -7.4580103E-16 | 3.4949792E-18 | 7.655336E-19 | -4.4324163E-21 | -3.2892041E-22 |
| 22 | 0 | 1.6633745E-19 | 7.8128438E-05 | -3.4489473E-06 | -1.9113379E-07 | 2.0913085E-08 | 1.3729827E-10 | -6.1124683E-11 | 2.2273722E-13 | 1.0821201E-13 | -6.5341676E-16 | -1.122557E-16 | 7.3424286E-19 | 6.1741222E-20 | -3.1426029E-22 | -1.3768474E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | Table 10 |
| f_2 | focal length | position 2 | 5.53 | mm | 0.0221 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
