# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49

- lens: US10955731B2/example-1
- source: US10955731B2
- example: Example 1, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.1
- f_number: 2.4 to 2.49
- half_field_deg: 68.5 to 66.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 6 aspheric surfaces. The
focal length is 1 to 1.1 mm at f/2.4 to 2.49, with a half field of 68.5 to 66.6 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 36.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d28 | d30 | d41 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 68.5 | 2.4044 | 2.58 | 0.4 | 151 |
| 2 | 1.1 | 2.49 | 66.6 | 1.0863 | 2.995 | 1.303 | 151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.1545 | 0.7999 | 1.53158 / 55.08 | asphere |
| 2 | -10.6553 | 0.56 | air | asphere |
| 3 | 9.1859 | 0.36 | 1.7725 / 49.62 |  |
| 4 | 5.0305 | 1.0131 | air |  |
| 5 | 7.4758 | 0.26 | 1.84666 / 23.78 |  |
| 6 | 3.9905 | 1.2632 | air |  |
| 7 | 10.3971 | 0.22 | 1.713 / 53.94 |  |
| 8 | 3.2212 | 3.0822 | air |  |
| 9 | -4.3318 | 1.0998 | 1.48749 / 70.44 |  |
| 10 | -15.4301 | 0.209 | air |  |
| 11 | -7.8593 | 1.4941 | 1.51742 / 52.43 |  |
| 12 | -5.6609 | 0.5386 | air |  |
| 13 | 13.8954 | 0.8753 | 1.8061 / 33.27 |  |
| 14 | -102.4289 | 2.9835 | air |  |
| 15 | 42.9097 | 0.5993 | 1.7495 / 35.28 |  |
| 16 | -18.59 | 8.1862 | air |  |
| 17 | 10.5567 | 2.5084 | 1.497 / 81.61 |  |
| 18 | -5.761 | 0.282 | 1.84666 / 23.78 |  |
| 19 | -13.0118 | 0.0722 | air |  |
| 20 | infinity | 0.28 | 1.84666 / 23.78 |  |
| 21 | 5.975 | 3.1496 | 1.497 / 81.61 |  |
| 22 | -8.5088 | 0.2737 | air |  |
| 23 | -4.8146 | 0.68 | 1.51007 / 56.24 | asphere |
| 24 | -4.2455 | 6.0218 | air | asphere |
| 25 | 10.8969 | 1.5566 | 1.80518 / 25.46 |  |
| 26 | 46.3502 | 16.9523 | air |  |
| 27 | -5.2628 | 0.6999 | 1.51007 / 56.24 | asphere |
| 28 | -5.6967 | d28 | air | asphere |
| 29 | 8.6244 | 0.9926 | 1.7725 / 49.62 |  |
| 30 | 270.4297 | d30 | air |  |
| 31 | 22.0413 | 0.2 | 1.84666 / 23.78 |  |
| 32 | 4.4142 | 0.9776 | 1.5168 / 64.20 |  |
| 33 | -33.1623 | 0.9953 | air |  |
| 34 | 18.0318 | 0.538 | 1.80518 / 25.46 |  |
| 35 | -36.5595 | 1.0531 | air |  |
| 36 | infinity | 2.7843 | air | stop |
| 37 | -3.6089 | 0.2 | 1.7725 / 49.62 |  |
| 38 | 5.4293 | 1.3198 | 1.497 / 81.61 |  |
| 39 | -5.4293 | 0.5908 | air |  |
| 40 | 32.4635 | 1.669 | 1.497 / 81.61 |  |
| 41 | -4.5285 | d41 | air |  |
| 42 | 27.8016 | 0.7396 | 1.84666 / 23.78 |  |
| 43 | -27.8016 | 2.5446 | air |  |
| 44 | infinity | 5.2096 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.588485309 | 5.80144623E-02 | -1.30172308E-02 | 9.48694342E-04 | 9.49648797E-04 | -4.90418674E-04 | 6.64281236E-05 | 1.70286164E-05 | -6.12543675E-06 | 1.28126795E-07 | 1.79154417E-07 | -1.90626245E-08 | -2.17463521E-09 | 4.39245344E-10 | 3.4490964E-12 | -4.32556851E-12 | 1.45963093E-13 | 1.61253971E-14 | -9.09523883E-16 |
| 2 | -3.67069029 | 6.20189624E-02 | -2.28104869E-02 | 6.47938847E-03 | -4.40369971E-04 | -2.67652006E-04 | -4.02834763E-05 | 5.45925049E-05 | -5.06072745E-06 | -2.75955188E-06 | 4.40168978E-07 | 7.33322706E-08 | -1.52138561E-08 | -1.14932546E-09 | 2.87686403E-10 | 9.84911065E-12 | -2.9051627E-12 | -3.76713714E-14 | 1.25705812E-14 |
| 23 | -3.16710178 | 0 | 7.41372713E-03 | -6.97790017E-03 | 3.36188936E-03 | 2.29165125E-04 | -8.31663692E-04 | 1.3874618E-04 | 1.09827462E-04 | -3.84449107E-05 | -4.87132704E-06 | 3.61614874E-06 | -9.41126971E-08 | -1.61630961E-07 | 1.50078312E-08 | 3.5426604E-09 | -4.69612379E-10 | -3.08935482E-11 | 4.99166058E-12 |
| 24 | -2.594149 | 0 | 6.49436894E-03 | -4.40306962E-03 | 1.01287937E-03 | 1.10786608E-03 | -6.7003903E-04 | -6.87254981E-05 | 1.3003118E-04 | -1.65722432E-05 | -1.01035495E-05 | 2.61248502E-06 | 3.14921349E-07 | -1.50947685E-07 | 5.46025075E-10 | 4.05254384E-09 | -2.46243709E-10 | -4.25149287E-11 | 3.98713891E-12 |
| 27 | -1 | 0 | -4.66319123E-04 | 1.74434014E-04 | 9.34045911E-06 | -5.20218194E-05 | 8.31727162E-06 | 1.83302991E-06 | -4.45787223E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | -1 | 0 | -2.99290155E-04 | 1.22129647E-04 | 1.12309083E-05 | -3.44676644E-05 | 5.07033633E-06 | 1.17237555E-06 | -2.58539659E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Two flat mirrors fold the light. They are left out here and the path is drawn straight: the
  thickness of surface 16 is the sum 4.3215 + 3.8647, that of surface 26 the sum 10.3125 + 6.6398.
- The table was read by an AI from the text of the patent and traced before it was taken.
