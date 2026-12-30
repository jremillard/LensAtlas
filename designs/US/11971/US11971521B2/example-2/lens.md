# Miniature camera lens, 4 elements, 1.73 mm, f/1.13

- lens: US11971521B2/example-2
- source: US11971521B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.73
- f_number: 1.13
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.73 mm at f/1.13, with a half field
of 42.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0787 | air | 0 in the patent, stop |
| 2 | 1.4467 | 0.256 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.1704 | 0.1109 | air | 2 in the patent, asphere |
| 4 | 1.172 | 0.3919 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.7221 | 0.2402 | air | 4 in the patent, asphere |
| 6 | -1.633 | 0.497 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -7.6934 | 0.0808 | air | 6 in the patent, asphere |
| 8 | 0.5484 | 0.3293 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.8389 | 0.3734 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -18.0958 | 0.088973 | 3.3823 | -42.023 | 222.48 | -629.82 | 916.99 | -465.14 | -310.24 | 333.5 |
| 3 | -19.4214 | 1.0816 | -15.076 | 109.88 | -543.61 | 1740 | -3547.5 | 4452.9 | -3140.5 | 953.51 |
| 4 | -18.8167 | 1.0271 | -5.403 | 13.83 | -7.2276 | -121.49 | 471.87 | -780.04 | 613.25 | -184.87 |
| 5 | -13.0704 | 0.32622 | -1.7941 | 12.224 | -63.513 | 177.15 | -284.1 | 264.77 | -133.68 | 28.423 |
| 6 | -15.2799 | 0.047392 | -1.5238 | 9.2779 | -31.326 | 58.191 | -56.641 | 23.441 | 1.8559 | -3.2566 |
| 7 | 39.0814 | -3.2521 | 17.751 | -70.297 | 194.71 | -368.44 | 463.51 | -368.04 | 166.44 | -32.571 |
| 8 | -6.4917 | 0.45335 | -1.8604 | 2.349 | 2.6889 | -14.724 | 23.481 | -19.072 | 7.9482 | -1.3461 |
| 9 | -1.4574 | 0.025559 | -1.9441 | 5.9218 | -10.039 | 10.418 | -6.6941 | 2.5688 | -0.53178 | 0.044758 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.73 | mm | 0.018 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -17.12 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.36 | mm | 0.0189 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.746 mm and the patent prints 1.73. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- Focal lengths and the printed total length follow from the table, but the paraxial focus is 0.12
  mm away from the printed image distance and real rays leave a blur of 0.02 mm. One of the spaces
  or radii is probably misprinted; which one is not known.
