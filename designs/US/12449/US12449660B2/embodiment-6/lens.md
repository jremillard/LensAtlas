# Headset eyepiece, 4 elements, 25.43 to 23.93 mm

- lens: US12449660B2/embodiment-6
- source: US12449660B2
- example: Embodiment 6, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.43 to 23.93
- f_number: not given
- half_field_deg: 44.95 to 49.95
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 4 elements and eight aspheric surfaces and three conic surfaces. The focal length is 25.43 to
23.93 mm, with a half field of 44.95 to 49.95 degrees. The light is reflected twice between a half
mirror and a reflective polarizer, so the eyepiece is short. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 10 mm diameter at the stop.
- Half field: see the table.
- Image: surface 21, plane.

| position | d3 | d19 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 4.953 | 1.57 | 25.43 | 44.95 |
| 2 | 0.1 | 6.427 | 23.93 | 49.95 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 72.876 | 6.165 | 1.547 / 53 | element 1 |
| 3 | even asphere | -69.987 | d3 | air |  |
| 4 | even asphere | -154.01 | 2 | 1.547 / 53 | element 2 |
| 5 | sphere | infinity | 0 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 9.072 | 1.547 / 53 | element 3 |
| 10 | even asphere | -52.94 | 2 | 1.657 / 20.9 | element 4 |
| 11 | even asphere | -89.538 | -2 | mirror | half mirror |
| 12 | even asphere | -52.94 | -9.072 | 1.547 / 53 | element 3, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 14 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 15 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 16 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 17 | sphere | infinity | 9.072 | 1.547 / 53 | element 3, passed again |
| 18 | even asphere | -52.94 | 2 | 1.657 / 20.9 | element 4, passed again |
| 19 | even asphere | -89.538 | d19 | air |  |
| 20 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.5346 | -3.2939E-05 | 2.3282E-07 | -1.2413E-09 | 3.2616E-12 | -2.2586E-15 | -7.0843E-18 | 0 |
| 3 | -96.963 | -6.1282E-05 | 3.616E-07 | -2.0622E-09 | 1.0896E-11 | -4.4438E-14 | 1.1038E-16 | -1.2542E-19 |
| 4 | 0 | 8.799E-06 | 3.4683E-09 | -9.5474E-12 | 5.4415E-14 | -5.7759E-17 | 1.5366E-21 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 3.3643 | -1.7357E-05 | 2.3658E-07 | -1.6878E-09 | 7.222E-12 | -1.7501E-14 | 2.2087E-17 | -1.1147E-20 |
| 11 | -0.50335 | 6.5383E-07 | 1.4623E-08 | -1.083E-10 | 4.3178E-13 | -9.7064E-16 | 1.1507E-18 | -5.4752E-22 |
| 12 | 3.3643 | -1.7357E-05 | 2.3658E-07 | -1.6878E-09 | 7.222E-12 | -1.7501E-14 | 2.2087E-17 | -1.1147E-20 |
| 18 | 3.3643 | -1.7357E-05 | 2.3658E-07 | -1.6878E-09 | 7.222E-12 | -1.7501E-14 | 2.2087E-17 | -1.1147E-20 |
| 19 | -0.50335 | 6.5383E-07 | 1.4623E-08 | -1.083E-10 | 4.3178E-13 | -9.7064E-16 | 1.1507E-18 | -5.4752E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.43 | mm | 0.09 | printed | Table 21 in text.md |
| f_2 | focal length | position 2 | 23.93 | mm | 0.09 | printed | Table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.555 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- Position 1 is for a near point, position 2 for a far point. The patent does not print the two
  distances. From the table, the picture on the display is seen at about 0.1 m and at about 1 m, so
  a distant object is imaged behind the display. The field and the focal length are printed for
  both.
- The table was read by an AI from the text of the patent and traced before it was taken.
