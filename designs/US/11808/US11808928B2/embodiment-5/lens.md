# Zoom lens, 5 elements, 0.66 mm, f/2.07

- lens: US11808928B2/embodiment-5
- source: US11808928B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.66
- f_number: 2.07
- half_field_deg: 65.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Combined zoom dual-camera lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 0.66 mm at f/2.07, with a
half field of 65.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 404 from surface 1.
- Stop: 0.05 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3988 | 0.24 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.294 | 0.7569 | air | asphere |
| 3 | 1.8212 | 0.7934 | 1.67 / 20.4 | element 2, asphere |
| 4 | -4.9885 | 0.2702 | air | asphere |
| 5 | -2.7908 | 0.2627 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.9609 | 0.1 | air | asphere |
| 7 | 1.3141 | 0.2407 | 1.67 / 20.4 | element 4, asphere |
| 8 | 1.2299 | 0.1588 | air | asphere |
| 9 | 2.8197 | 0.5526 | 1.54 / 55.9 | element 5, asphere |
| 10 | -0.7253 | 0.2887 | air | asphere |
| 11 | infinity | 0.2121 | 1.52 / 64.2 |  |
| 12 | infinity | 0.6226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.9088 | 0.65119 | -0.66737 | 0.4954 | -0.26323 | 0.097613 | -0.024518 | 0.0039658 | -0.00037181 | 1.5307e-05 |
| 2 | 0.0652 | 0.37792 | -1.0715 | 10.595 | -40.376 | 83.612 | -103.25 | 74.636 | -29.003 | 4.6731 |
| 3 | 0.2043 | -0.34732 | 0.95981 | -2.3267 | 1.5388 | 6.0047 | -19.583 | 25.218 | -15.351 | 3.6366 |
| 4 | 3.198 | -0.28703 | 1.2621 | -5.6391 | 17.33 | -34.437 | 42.572 | -29.773 | 9.0726 | -0.11113 |
| 5 | 22.1647 | -0.28377 | -1.098 | 85.469 | -1028.3 | 7288.9 | -33342 | 96915 | -163210 | 122370 |
| 6 | 43.1719 | -1.9037 | 12.426 | 263.23 | -8714.7 | 137430 | -1317400 | 7648500 | -24591000 | 33618000 |
| 7 | -22.5293 | -2.0625 | 47.769 | -1665.3 | 41939 | -671080 | 6737500 | -41170000 | 139930000 | -202760000 |
| 8 | -0.7248 | -1.9212 | 11.805 | -77.689 | 342.86 | 800.76 | -22161 | 126800 | -321830 | 313900 |
| 9 | 11.7497 | -0.98031 | 8.3824 | -64.655 | 419.16 | -1768.8 | 4680.1 | -7580.6 | 6902 | -2712 |
| 10 | -0.1409 | 0.33109 | 0.0046224 | 8.5742 | -60.407 | 310.29 | -1038.2 | 2277.4 | -2833.1 | 1472.4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.66 | mm | 0.0078 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.6226 | mm | 0.013 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 0.6532 mm and the patent prints 0.66. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The image distance `bf` is 0.016 mm longer than the table gives, because the indices are printed
  with two decimals only.
