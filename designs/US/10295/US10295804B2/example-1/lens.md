# Projection zoom lens with an image inside, 20 elements, 4.19 to 4.4 mm, f/2

- lens: US10295804B2/example-1
- source: US10295804B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.19 to 4.4
- f_number: 2
- half_field_deg: 66.8 to 65.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus that forms an intermediate image at a postion conjugate to a
reduction side imaging plane and causes the intermediate image to be re-imaged on a magnification
side imaging plane". It has 20 elements with 6 aspheric surfaces. The focal length is 4.19 to 4.4 mm
at f/2, with a half field of 66.8 to 65.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 29. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent prints the distance rounded to 0.00. The last thickness is the paraxial
  focus.

| position | focal length | F-number | half field (deg) | d12 | d22 | d25 | d34 | d38 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 2 | 66.8 | 15.09 | 15.11 | 15.32 | 1.01 | 0.00198809 | 489.66 |
| 2 | 4.4 | 2 | 65.9 | 14.49 | 13.27 | 16.34 | 2.43 | 0.001983512 | 489.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.3018 | 2.6651 | 1.53158 / 55.08 | asphere |
| 2 | -6.5115 | 5.1726 | air | asphere |
| 3 | 54.4074 | 1.7247 | 1.6968 / 55.53 |  |
| 4 | 15.38 | 5.0295 | air |  |
| 5 | 49.8134 | 1.2421 | 1.804 / 46.58 | asphere |
| 6 | 11.4728 | 10.2287 | air |  |
| 7 | -14.9695 | 1.7357 | 1.59282 / 68.62 |  |
| 8 | -29.4133 | 0.9579 | air |  |
| 9 | -216.2969 | 5.4433 | 1.83481 / 42.72 |  |
| 10 | -49.5437 | 1.7247 | air |  |
| 11 | 141.3794 | 8.1635 | 1.90366 / 31.31 |  |
| 12 | -97.8638 | d12 | air |  |
| 13 | 42.4386 | 11.3792 | 1.497 / 81.54 |  |
| 14 | -38.341 | 11.8726 | air |  |
| 15 | 17.8198 | 10.351 | 1.59282 / 68.62 |  |
| 16 | -24.4391 | 0.9317 | 1.80518 / 25.46 |  |
| 17 | 23.2331 | 6.5323 | 1.497 / 81.54 |  |
| 18 | -36.5216 | 1.8 | air |  |
| 19 | 19.9504 | 3.1375 | 1.491 / 57.58 | asphere |
| 20 | 26.4419 | 27.4815 | air | asphere |
| 21 | -41.0636 | 7.3389 | 1.834 / 37.16 | asphere |
| 22 | -21.7501 | d22 | air |  |
| 23 | 65.7787 | 8.5029 | 1.83481 / 42.72 |  |
| 24 | -27.8165 | 1.449 | 1.84666 / 23.78 |  |
| 25 | -70.8402 | d25 | air |  |
| 26 | 43.8585 | 1.0346 | 1.89286 / 20.36 |  |
| 27 | 16.3002 | 1.2182 | air |  |
| 28 | 29.0314 | 2.8237 | 1.90366 / 31.31 |  |
| 29 | -128.8598 | 8.9215 | air |  |
| 30 | -26.6875 | 0.6903 | 1.84666 / 23.78 |  |
| 31 | 21.6047 | 13.1872 | 1.59282 / 68.62 |  |
| 32 | -64.7987 | 2.0672 | air |  |
| 33 | 174.4992 | 5.6141 | 1.497 / 81.54 |  |
| 34 | -22.8012 | d34 | air |  |
| 35 | 81.491 | 2.725 | 1.89286 / 20.36 |  |
| 36 | -106.1259 | 12.5215 | air |  |
| 37 | infinity | 22.2759 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | d38 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.281535577 | 5.23578863E-03 | -9.609454642E-05 | -3.417342323E-05 | 2.393103761E-06 | 2.356160645E-08 | -7.704930337E-09 | 1.524250488E-10 | 1.152728344E-11 | -4.628723471E-13 | -7.544417262E-15 | 5.946627691E-16 | -4.388916522E-19 | -4.048519425E-19 | 3.654802831E-21 | 1.427640048E-22 | -2.002803443E-24 | -2.053537167E-26 | 3.588019308E-28 |
| 2 | -2.779455754 | 4.829025389E-03 | -2.050901737E-04 | 1.498597667E-04 | -4.121200708E-05 | 5.725633343E-06 | -5.439127275E-07 | 4.031149971E-08 | -2.351866483E-09 | 1.005998594E-10 | -2.874709467E-12 | 5.077724555E-14 | -6.570523507E-16 | 1.341568597E-17 | -1.982908001E-19 | -2.989329943E-21 | 9.165012117E-23 | 5.57055221E-25 | -1.93748867E-26 |
| 5 | 0 | 0 | -1.960082876E-05 | 0 | 1.166446116E-07 | 0 | -5.895583355E-11 | 0 | -2.77893E-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -128.8935555 | -8.304303596E-04 | 2.725631966E-03 | -7.633170821E-04 | 2.210225222E-05 | 1.793272746E-05 | -2.098936733E-06 | -1.757191787E-07 | 3.426904198E-08 | 9.354895358E-10 | -2.810119554E-10 | -2.76556772E-12 | 1.320785397E-12 | 3.916091125E-15 | -3.610002363E-15 | -8.190872979E-19 | 5.351178262E-18 | -2.546808602E-21 | -3.334925057E-21 |
| 20 | 4.435753286 | 1.253573891E-03 | -1.092034939E-03 | 4.643524889E-04 | -6.371363228E-05 | -1.447444636E-05 | 3.901509263E-06 | 1.097257886E-07 | -9.837739715E-08 | 3.419576172E-09 | 1.24464572E-09 | -8.132111342E-11 | -8.234131811E-12 | 7.186170331E-13 | 2.531114055E-14 | -2.94534039E-15 | -1.322774474E-17 | 4.656736614E-18 | -6.607949738E-20 |
| 21 | 0 | 0 | -4.44535E-06 | 0 | -2.134238525E-08 | 0 | 8.07207E-12 | 0 | 1.165780975E-14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | Table 1 |
| f_2 | focal length | position 2 | 4.4 | mm | 0.0176 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced at full aperture, the image is sharpest about 0.11 mm behind the paraxial focus, over the
  whole field.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
