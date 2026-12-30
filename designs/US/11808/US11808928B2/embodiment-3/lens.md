# Zoom lens, 5 elements, 7.49 mm, f/2.52

- lens: US11808928B2/embodiment-3
- source: US11808928B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 2.52
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Combined zoom dual-camera lens
assembly". It has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table
gives 7.77 mm.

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
- Half field: 17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7334 | air | 0 in the patent, stop |
| 2 | 1.8082 | 0.9274 | 1.55 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 2.6429 | 0.0305 | air | 2 in the patent, asphere |
| 4 | 2.7027 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.6648 | 0.8574 | air | 4 in the patent, asphere |
| 6 | 2.5058 | 0.634 | 1.51 / 56.23 | 5 in the patent, element 3, asphere |
| 7 | 5.7061 | 0.3893 | air | 6 in the patent, asphere |
| 8 | -8.5665 | 0.2346 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 15.2986 | 1.736 | air | 8 in the patent, asphere |
| 10 | -1.1383 | 0.7212 | 1.62 / 25.6 | 9 in the patent, element 5, asphere |
| 11 | -5.6857 | 0.0451 | air | 10 in the patent, asphere |
| 12 | infinity | 0.25 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.0446 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2107 | 0.0036889 | -0.024652 | 0.072007 | -0.11752 | 0.10817 | -0.058867 | 0.01872 | -0.0032218 | 0.00023221 |
| 3 | 0 | -0.43878 | 0.59723 | -0.61936 | 0.68893 | -0.66371 | 0.42034 | -0.15816 | 0.03221 | -0.0027434 |
| 4 | 0 | -0.37406 | 0.64942 | -0.82833 | 1.0797 | -1.05 | 0.6222 | -0.20706 | 0.03407 | -0.0019084 |
| 5 | 0 | -0.0083069 | 0.31194 | -0.85913 | 1.8522 | -2.4694 | 2.0362 | -1.0194 | 0.285 | -0.034311 |
| 6 | 0.6719 | -0.016012 | -0.039464 | 0.20154 | -0.56718 | 0.99508 | -1.0857 | 0.71339 | -0.25889 | 0.039771 |
| 7 | 0 | -0.080637 | 0.010254 | -0.22387 | 0.58393 | -0.86187 | 0.8004 | -0.45066 | 0.13819 | -0.017469 |
| 8 | 57.2672 | 0.15619 | -0.35111 | 0.9012 | -2.6814 | 5.3276 | -6.6967 | 5.2412 | -2.3312 | 0.45051 |
| 9 | -24.941 | 0.22686 | -0.059996 | -0.28845 | 1.0798 | -2.2788 | 3.16 | -2.725 | 1.3285 | -0.27917 |
| 10 | -1 | -0.12738 | 0.51038 | -1.0278 | 1.3384 | -1.1602 | 0.62765 | -0.19069 | 0.024827 | -4.0045e-05 |
| 11 | 4.5056 | -1.3879 | 3.4227 | -5.1157 | 4.9742 | -3.2175 | 1.3722 | -0.37112 | 0.057771 | -0.0039542 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.17 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.0446 | mm | 0.16 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Surface 11: the patent prints the radius 5.6857. The text calls this face convex to the image, and
  only -5.6857 gives the printed focal length of the last lens, -2.45 mm (5.6857 gives -1.47 mm).
  The minus sign was lost in the patent.
- Focal length: the table gives 7.339 mm and the patent prints 7.49. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
