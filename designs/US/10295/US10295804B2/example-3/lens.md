# Projection zoom lens with an image inside, 20 elements, 3.44 to 3.61 mm, f/2

- lens: US10295804B2/example-3
- source: US10295804B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.44 to 3.61
- f_number: 2
- half_field_deg: 70.8 to 70
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus that forms an intermediate image at a postion conjugate to a
reduction side imaging plane and causes the intermediate image to be re-imaged on a magnification
side imaging plane". It has 20 elements with 6 aspheric surfaces. The focal length is 3.44 to 3.61
mm at f/2, with a half field of 70.8 to 70 degrees. The table gives 2 positions.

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
- Image plane: the patent prints the distance rounded to 0.00. The last thickness is the paraxial
  focus.

| position | focal length | F-number | half field (deg) | d22 | d25 | d34 | d38 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.44 | 2 | 70.8 | 7.56 | 20.09 | 1.01 | 0.001365238 | 489.66 |
| 2 | 3.61 | 2 | 70 | 4.23 | 21.47 | 2.95 | 0.002439978 | 489.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.9261 | 3.1028 | 1.53158 / 55.08 | asphere |
| 2 | -6.6674 | 9.2268 | air | asphere |
| 3 | 87.9406 | 1.7243 | 1.6968 / 55.53 |  |
| 4 | 17.5353 | 7.2616 | air |  |
| 5 | 54.2864 | 1.2408 | 1.804 / 46.58 | asphere |
| 6 | 14.2107 | 14.918 | air |  |
| 7 | -15.9688 | 4.5125 | 1.59282 / 68.62 |  |
| 8 | -22.0377 | 0.1922 | air |  |
| 9 | -187.1105 | 3.3112 | 1.83481 / 42.72 |  |
| 10 | -50.1636 | 1.7243 | air |  |
| 11 | 109.2648 | 5.8546 | 1.90366 / 31.31 |  |
| 12 | -134.3402 | 21.2535 | air |  |
| 13 | 53.6247 | 10.9636 | 1.59282 / 68.62 |  |
| 14 | -38.6576 | 5.0139 | air |  |
| 15 | 21.6966 | 6.6322 | 1.59282 / 68.62 |  |
| 16 | -21.8692 | 1.418 | 1.80518 / 25.46 |  |
| 17 | 19.6183 | 7.1138 | 1.497 / 81.54 |  |
| 18 | -35.1083 | 4.4075 | air |  |
| 19 | 24.1707 | 3.1734 | 1.491 / 57.58 | asphere |
| 20 | 39.603 | 25.169 | air | asphere |
| 21 | -41.1759 | 13.4971 | 1.834 / 37.16 | asphere |
| 22 | -24.3035 | d22 | air |  |
| 23 | 75.929 | 11.1603 | 1.83481 / 42.72 |  |
| 24 | -29.2766 | 2.2063 | 1.84666 / 23.78 |  |
| 25 | -104.0156 | d25 | air |  |
| 26 | 42.2806 | 6.7602 | 1.89286 / 20.36 |  |
| 27 | 18.8129 | 0.8641 | air |  |
| 28 | 47.3959 | 3.5848 | 1.90366 / 31.31 |  |
| 29 | -62.062 | 5.092 | air |  |
| 30 | -17.9944 | 3.8293 | 1.84666 / 23.78 |  |
| 31 | 27.2161 | 8.973 | 1.59282 / 68.62 |  |
| 32 | -26.3998 | 7.0962 | air |  |
| 33 | 148.9135 | 4.8282 | 1.497 / 81.54 |  |
| 34 | -28.1958 | d34 | air |  |
| 35 | 86.4463 | 4.8269 | 1.89286 / 20.36 |  |
| 36 | -100.497 | 12.4105 | air |  |
| 37 | infinity | 22.2759 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | d38 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.709620226 | 3.802116478E-03 | -6.920395872E-05 | -1.887719355E-05 | 1.215991325E-06 | 9.562726472E-09 | -3.070001121E-09 | 5.331954285E-11 | 3.637370404E-12 | -1.245291817E-13 | -1.955106927E-15 | 1.242274587E-16 | 5.122877813E-20 | -6.580051362E-20 | 4.62300695E-22 | 1.806836733E-23 | -2.076038239E-25 | -2.025100454E-27 | 2.942865285E-29 |
| 2 | -5.042577349 | 3.19768514E-03 | -2.667550481E-04 | 2.224189488E-04 | -5.665061931E-05 | 8.111822492E-06 | -8.25284042E-07 | 6.532854521E-08 | -3.999545095E-09 | 1.779901747E-10 | -5.345428147E-12 | 1.028001394E-13 | -1.4742078E-15 | 2.754628597E-17 | -3.585534397E-19 | -6.315267468E-21 | 1.817206187E-22 | 1.303745561E-24 | -4.327463176E-26 |
| 5 | 0 | 0 | -3.044881706E-05 | 0 | 1.143040846E-07 | 0 | -5.780794296E-11 | 0 | -2.991677388E-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -115.5296328 | -4.825969245E-04 | 1.547674504E-03 | -5.017262288E-04 | 2.361636746E-05 | 9.892470914E-06 | -1.259475102E-06 | -7.870898351E-08 | 1.693731998E-08 | 3.180909869E-10 | -1.175784046E-10 | -5.731586381E-13 | 4.716136056E-13 | -1.482044474E-16 | -1.104006173E-15 | 2.092083165E-18 | 1.40474536E-18 | -2.189098996E-21 | -7.528969642E-22 |
| 20 | 2.84172658 | -7.383456856E-04 | 2.323270573E-04 | -1.201176451E-04 | -2.099264954E-05 | 8.704897682E-06 | 8.944815871E-08 | -2.24826651E-07 | 6.717377239E-09 | 3.271661134E-09 | -1.671490508E-10 | -2.735005319E-11 | 1.769980415E-12 | 1.304432112E-13 | -9.762996525E-15 | -3.296155048E-16 | 2.753508671E-17 | 3.414418777E-19 | -3.147585736E-20 |
| 21 | 0 | 0 | -1.706536585E-06 | 0 | -2.166355292E-08 | 0 | 7.536164635E-12 | 0 | 2.417046001E-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.44 | mm | 0.0138 | printed | Table 7 |
| f_2 | focal length | position 2 | 3.61 | mm | 0.0144 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric and that the pupil lies near the space
  between the front and the rear part of the relay group. With the stop at this surface the traced
  picture is sharp up to the edge at both positions.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
