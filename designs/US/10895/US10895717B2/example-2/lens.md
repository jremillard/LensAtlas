# Projection zoom lens with an image inside, 18 elements, 4.43 to 4.46 mm, f/2.39

- lens: US10895717B2/example-2
- source: US10895717B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.43 to 4.46
- f_number: 2.39
- half_field_deg: 65.7 to 65.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 18 elements with 4 aspheric surfaces. The
focal length is 4.43 to 4.46 mm at f/2.39, with a half field of 65.7 to 65.6 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.39 | 65.7 | 2.019 | 14.125 | 24.053 | 900.832 |
| 2 | 4.46 | 2.39 | 65.6 | 2.048 | 13.922 | 24.227 | infinity |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.9598 | 2.324 | 1.53158 / 55.08 | asphere |
| 2 | -15.071 | 14.747 | air | asphere |
| 3 | 28.8372 | 1.134 | 1.90525 / 35.04 |  |
| 4 | 15.5304 | 3.777 | air |  |
| 5 | 20.2642 | 0.85 | 1.90366 / 31.31 |  |
| 6 | 10.7505 | 8.515 | air |  |
| 7 | -36.0726 | 1.985 | 1.72047 / 34.71 |  |
| 8 | -27.9411 | 0.552 | air |  |
| 9 | -23.3687 | 1.517 | 1.6968 / 55.53 |  |
| 10 | 21.5644 | d10 | air |  |
| 11 | 42.1902 | 6.713 | 1.65412 / 39.68 |  |
| 12 | -34.5342 | d12 | air |  |
| 13 | 47.8868 | 8.337 | 1.72342 / 37.95 |  |
| 14 | -46.2036 | d14 | air |  |
| 15 | 120.6363 | 5.335 | 1.6516 / 58.55 |  |
| 16 | -15.5509 | 1.666 | 1.80518 / 25.46 |  |
| 17 | 23.2665 | 6.602 | 1.497 / 81.61 |  |
| 18 | -24.2261 | 1.361 | air |  |
| 19 | 50.9414 | 3.414 | 1.713 / 53.87 |  |
| 20 | -85.8234 | 42.339 | air |  |
| 21 | 248.726 | 2.957 | 1.80625 / 40.91 | asphere |
| 22 | -84.9175 | 42.958 | air | asphere |
| 23 | 157.7357 | 6.813 | 1.51633 / 64.14 |  |
| 24 | -23.8075 | 1.513 | 1.72342 / 37.95 |  |
| 25 | -37.883 | 50.568 | air |  |
| 26 | -50.4687 | 2.008 | 1.85026 / 32.27 |  |
| 27 | 35.4488 | 5.265 | 1.497 / 81.54 |  |
| 28 | -41.5404 | 0.529 | air |  |
| 29 | 45.1503 | 7.064 | 1.497 / 81.61 |  |
| 30 | -63.4429 | 14.64 | air |  |
| 31 | 59.5028 | 2.54 | 1.89286 / 20.36 |  |
| 32 | 845.1934 | 12.783 | air |  |
| 33 | infinity | 49.915 | 1.51633 / 64.14 | plane plate |
| 34 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.27242491 | 8.662156848E-03 | -5.979883257E-04 | -1.193752467E-06 | 2.519241919E-06 | -9.447788977E-08 | -4.015533219E-09 | 2.991799232E-10 | 1.554833828E-12 | -4.473108241E-13 | 3.649654114E-15 | 3.755704385E-16 | -5.784013754E-18 | -1.809376883E-19 | 3.670309035E-21 | 4.667044533E-23 | -1.127342159E-24 | -4.989861801E-27 | 1.379836243E-28 |
| 2 | -4.916831244 | 8.082261506E-03 | -6.861552452E-04 | 1.66174649E-05 | -8.840117038E-07 | 3.180903675E-07 | -2.222228113E-08 | -1.968919855E-10 | 6.26890409E-11 | -7.608651564E-13 | -8.345769002E-14 | 1.499778307E-15 | 7.59300019E-17 | -1.75209245E-18 | -2.554955682E-20 | 4.309396831E-22 | 1.652388949E-23 | -2.783877114E-25 | 2.920444702E-28 |
| 21 | 0 | 7.321832983E-19 | -4.674753076E-05 | 5.119086825E-06 | 5.923076187E-07 | -9.9560232E-08 | 4.736913686E-09 | -2.221343627E-10 | 2.141272582E-11 | -7.50653316E-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | -3.288165826E-19 | -3.606675429E-05 | 4.738698501E-06 | 2.576173454E-07 | -3.267137839E-08 | -3.326518333E-09 | 4.087113163E-10 | -6.1336226E-12 | -2.508304412E-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.43 | mm | 0.0177 | printed | Table 4 |
| f_2 | focal length (absolute value) | position 2 | 4.46 | mm | 0.0178 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
