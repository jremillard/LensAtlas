# Camera lens, 9 elements, 37.71 mm, f/2.1

- lens: US9671594B2/example-3
- source: US9671594B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.71
- f_number: 2.1
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 37.71 mm at f/2.1, with a half field of 21
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.9779 | 3 | 1.883 / 40.76 | element 1 |
| 2 | 258.33611 | 0.1 | air |  |
| 3 | 29.92078 | 4.135 | 1.755 / 52.32 | element 2 |
| 4 | -609.75609 | 1.75 | 1.89286 / 20.36 | element 3 |
| 5 | 62.70949 | 4.253 | air |  |
| 6 | -78.01548 | 0.825 | 1.755 / 52.32 | element 4 |
| 7 | 16.66677 | 5.719 | air |  |
| 8 | infinity | 3.725 | air | stop |
| 9 | 59.05594 | 3.12 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -28.66738 | 0.182 | air | asphere |
| 11 | -55.4464 | 4.231 | 1.7725 / 49.6 | element 6 |
| 12 | -12.58094 | 0.875 | 1.60342 / 38.03 | element 7 |
| 13 | 36.54963 | 6.876 | 1.7725 / 49.6 | element 8 |
| 14 | -36.54963 | 5.525 | air |  |
| 15 | -17.38976 | 1.35 | 1.51633 / 64.06 | element 9, asphere |
| 16 | -40.56295 | 9.316 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | 1.9420811E-18 | -1.6260164E-04 | 2.3250117E-04 | -1.6085217E-04 | 4.6836802E-05 | -2.6857015E-06 | -1.2428891E-06 |
| 10 | -0.54007933 | 1.1842379E-17 | -9.3380076E-05 | 2.6421332E-04 | -2.8399625E-04 | 1.4335761E-04 | -3.2683765E-05 | -1.9633435E-07 |
| 15 | -2.6703883 | -9.9807375E-18 | 1.1193492E-04 | 1.7757966E-04 | -9.5226683E-05 | 1.362279E-05 | 2.0095618E-06 | -7.5529448E-07 |
| 16 | 9.635854 | -5.9260629E-18 | 2.9994874E-04 | 3.4229645E-05 | -4.0292692E-05 | 9.5100563E-06 | -4.3220804E-07 | -1.9997781E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 1.6311463E-07 | -3.2701609E-08 | 2.1598588E-08 | -1.7189943E-09 | -1.0528507E-09 | 1.8221999E-10 | 1.1312345E-11 |
| 10 | 1.6640006E-06 | -2.3489074E-07 | -2.8093919E-08 | 8.643657E-09 | 2.8134197E-11 | -1.5280705E-10 | 6.1642882E-12 |
| 15 | 2.4097342E-08 | 1.3886047E-08 | -1.4439522E-09 | -8.0324917E-11 | 2.0151466E-11 | -6.3095537E-13 | -1.005862E-13 |
| 16 | 3.2600777E-08 | 5.8047746E-10 | -5.9616513E-10 | 4.3217369E-11 | 3.9792703E-12 | -7.0180357E-13 | 5.1251512E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -4.1240219E-12 | 1.0545025E-13 | 2.905438E-14 | -1.7804473E-15 |
| 10 | 1.4546347E-12 | -9.4976464E-14 | -5.9678121E-15 | 4.8808138E-16 |
| 15 | 9.9629019E-15 | -5.6946734E-17 | -3.4393417E-17 | 1.3839733E-18 |
| 16 | 4.1710899E-15 | -1.6285712E-16 | -8.7396834E-18 | 4.8452808E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.71 | mm | 0.151 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
