# Miniature camera lens, 6 elements, 6 mm, f/1.31

- lens: US11914109B2/example-6
- source: US11914109B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.31
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group
including six lenses of ++−+−−, ++−++−, ++−+−+ or −+−++− refractive powers". It has 6 elements and
12 aspheric surfaces. The focal length is 6 mm at f/1.31, with a half field of 23.9 degrees.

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
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.1233 | air | 0 in the patent, stop |
| 2 | 2.7 | 0.9218 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.7652 | 0.0269 | air | 2 in the patent, asphere |
| 4 | 1.7805 | 1.1987 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 13.0169 | 0.0781 | air | 4 in the patent, asphere |
| 6 | -9.0955 | 0.24 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 3.2049 | 0.2296 | air | 6 in the patent, asphere |
| 8 | 1.8386 | 0.267 | 1.67 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.3778 | 1.1576 | air | 8 in the patent, asphere |
| 10 | -126.314 | 0.5493 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -103.1972 | 0.3063 | air | 10 in the patent, asphere |
| 12 | 1.7899 | 0.3101 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1.5714 | 0.2784 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7249 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1252 | 0.002294 | -0.0072186 | 0.02615 | -0.055658 | 0.073568 | -0.064675 | 0.039341 | -0.016922 | 0.0051865 | -0.0011256 | 0.00016901 | -1.6698e-05 | 9.7643e-07 | -2.5601e-08 |
| 3 | -0.4162 | -0.13415 | 0.29153 | -0.56773 | 0.79773 | -0.8023 | 0.58406 | -0.31097 | 0.12171 | -0.034932 | 0.0072571 | -0.0010614 | 0.00010359 | -6.0546e-06 | 1.6023e-07 |
| 4 | -0.9967 | -0.12274 | 0.30482 | -0.62428 | 0.92401 | -0.98425 | 0.76362 | -0.43682 | 0.18567 | -0.058639 | 0.013615 | -0.0022643 | 0.00025599 | -1.7661e-05 | 5.6201e-07 |
| 5 | -74.2506 | 0.018852 | 0.066147 | -0.32057 | 0.97434 | -2.0695 | 2.8907 | -2.6968 | 1.7291 | -0.77528 | 0.24341 | -0.05255 | 0.0074428 | -0.00062336 | 2.3417e-05 |
| 6 | -5.0349 | 0.016507 | 0.30724 | -1.0284 | 2.3846 | -4.1046 | 5.0782 | -4.4669 | 2.8022 | -1.256 | 0.39915 | -0.08781 | 0.012711 | -0.0010883 | 4.1706e-05 |
| 7 | 0.6089 | -0.097501 | 0.33225 | -0.098449 | -2.7607 | 12.329 | -30.255 | 49.262 | -56.128 | 45.504 | -26.175 | 10.453 | -2.7591 | 0.43336 | -0.030711 |
| 8 | -0.0338 | -0.17702 | 0.014502 | 0.8979 | -5.3301 | 18.475 | -43.458 | 72.36 | -86.65 | 74.799 | -46.085 | 19.75 | -5.5896 | 0.93864 | -0.070794 |
| 9 | 0.7299 | -0.059796 | -0.20759 | 1.7526 | -8.9994 | 31.233 | -76.051 | 133.04 | -169.15 | 156.49 | -104.22 | 48.659 | -15.108 | 2.8004 | -0.23437 |
| 10 | 94.4995 | -0.052774 | 0.095478 | -0.19416 | 0.12081 | 0.40627 | -1.3248 | 2.0117 | -1.9256 | 1.2469 | -0.55524 | 0.16781 | -0.032903 | 0.0037753 | -0.00019232 |
| 11 | -99 | -0.21257 | 0.49145 | -1.1728 | 2.254 | -3.3338 | 3.7319 | -3.1477 | 1.9917 | -0.93663 | 0.32153 | -0.078061 | 0.012668 | -0.0012305 | 5.4008e-05 |
| 12 | -13.3042 | -0.22728 | 0.056575 | 0.17048 | -0.45423 | 0.69463 | -0.73778 | 0.56088 | -0.30773 | 0.12173 | -0.034334 | 0.0067245 | -0.00086815 | 6.6374e-05 | -2.2748e-06 |
| 13 | -1 | -0.37179 | 0.29665 | -0.21002 | 0.087283 | 0.030028 | -0.085576 | 0.075104 | -0.040292 | 0.014624 | -0.0036726 | 0.0006307 | -7.0838e-05 | 4.6951e-06 | -1.3938e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.17 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.856 mm and the patent prints 6.00. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The aspheric terms go to the 30th order and are printed with five digits. Real rays focus within
  0.004 mm in the inner 60 % of the pupil; at its edge the rounding of the terms leaves a larger
  blur.
