# Miniature camera lens, 6 elements, 5.89 mm, f/1.32

- lens: US11914109B2/example-3
- source: US11914109B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.89
- f_number: 1.32
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group
including six lenses of ++−+−−, ++−++−, ++−+−+ or −+−++− refractive powers". It has 6 elements and
12 aspheric surfaces. The focal length is 5.89 mm at f/1.32, with a half field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.0631 | air | 0 in the patent, stop |
| 2 | 2.6945 | 0.8632 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.9099 | 0.02 | air | 2 in the patent, asphere |
| 4 | 1.784 | 1.1576 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 13.7669 | 0.0705 | air | 4 in the patent, asphere |
| 6 | -10.0645 | 0.24 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 2.9924 | 0.2394 | air | 6 in the patent, asphere |
| 8 | 1.6798 | 0.2675 | 1.67 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.1142 | 1.1622 | air | 8 in the patent, asphere |
| 10 | 39.446 | 0.5199 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 108.1847 | 0.3723 | air | 10 in the patent, asphere |
| 12 | 2.205 | 0.3 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1.7057 | 0.184 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6434 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1218 | 0.0047392 | -0.020264 | 0.071946 | -0.15248 | 0.20618 | -0.18828 | 0.12013 | -0.05454 | 0.017711 | -0.0040813 | 0.00065128 | -6.8386e-05 | 4.2479e-06 | -1.182e-07 |
| 3 | 0.0059 | -0.15069 | 0.41137 | -0.94954 | 1.5194 | -1.7016 | 1.3623 | -0.79194 | 0.33675 | -0.10456 | 0.023411 | -0.0036765 | 0.00038389 | -2.3921e-05 | 6.727e-07 |
| 4 | -0.9676 | -0.1346 | 0.39436 | -0.8755 | 1.2923 | -1.255 | 0.77707 | -0.2637 | 0.0018902 | 0.04559 | -0.023918 | 0.0065697 | -0.001065 | 9.6457e-05 | -3.7791e-06 |
| 5 | -79.0987 | 0.021649 | 0.13186 | -0.70282 | 1.8039 | -2.971 | 3.3288 | -2.6007 | 1.438 | -0.56647 | 0.15837 | -0.030838 | 0.0040007 | -0.00031301 | 1.1253e-05 |
| 6 | -2.9214 | 0.021179 | 0.37251 | -1.5268 | 3.9173 | -6.9609 | 8.7965 | -8.0533 | 5.4069 | -2.6696 | 0.9597 | -0.24445 | 0.041773 | -0.0042888 | 0.00019961 |
| 7 | 0.5477 | -0.11845 | 0.58554 | -1.9223 | 5.2467 | -11.07 | 17.716 | -21.661 | 20.38 | -14.716 | 8.0167 | -3.1805 | 0.86364 | -0.14287 | 0.010811 |
| 8 | 0.0216 | -0.17083 | -0.18453 | 2.8961 | -16.78 | 60.811 | -150.81 | 265.29 | -336.43 | 308.47 | -202.51 | 92.747 | -28.127 | 5.0729 | -0.41174 |
| 9 | 0.7826 | -0.092219 | 0.29669 | -3.0785 | 20.286 | -87.494 | 258.08 | -535.52 | 794.09 | -844.92 | 639.72 | -336.27 | 116.6 | -23.973 | 2.2131 |
| 10 | 59.7816 | -0.056677 | 0.07766 | -0.20802 | 0.48533 | -0.98687 | 1.5423 | -1.7686 | 1.4705 | -0.8811 | 0.37544 | -0.11064 | 0.021381 | -0.0024327 | 0.00012338 |
| 11 | 73.8854 | -0.16406 | 0.33994 | -0.79951 | 1.5383 | -2.275 | 2.5059 | -2.0417 | 1.2277 | -0.54176 | 0.17296 | -0.038839 | 0.0058169 | -0.00052199 | 2.1262e-05 |
| 12 | -15.9353 | -0.26276 | 0.023122 | 0.46985 | -1.1548 | 1.6762 | -1.6795 | 1.2083 | -0.63204 | 0.24012 | -0.065414 | 0.012427 | -0.0015609 | 0.0001164 | -3.8999e-06 |
| 13 | -6.1251 | -0.25923 | 0.16888 | 0.023591 | -0.27161 | 0.42828 | -0.40635 | 0.26578 | -0.12463 | 0.042313 | -0.010323 | 0.0017648 | -0.00020068 | 1.3632e-05 | -4.1846e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.17 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.74 mm and the patent prints 5.89. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
- The aspheric terms go to the 30th order and are printed with five digits. Real rays focus within
  0.004 mm in the inner 60 % of the pupil; at its edge the rounding of the terms leaves a larger
  blur.
