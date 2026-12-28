# Miniature camera lens, 6 elements, 3.887 mm, f/2

- lens: US10935765B2/embodiment-2
- source: US10935765B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.887
- f_number: 2
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.887 mm at f/2, with a half field of
42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.167 | air | stop in the patent, stop |
| 2 | 2.318 | 0.318 | 2.1002 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.811 | 0.065 | air | 2 in the patent, asphere |
| 4 | 7.703 | 0.559 | 1.5604 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 16.983 | 0.032 | air | 4 in the patent, asphere |
| 6 | 4.567 | 0.232 | 1.7525 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.826 | 0.177 | air | 6 in the patent, asphere |
| 8 | 12.152 | 0.547 | 1.618 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -7.246 | 0.426 | air | 8 in the patent, asphere |
| 10 | -3.85 | 0.371 | 2.0944 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -11.418 | 0.194 | air | 10 in the patent, asphere |
| 12 | 1.44 | 1.021 | 1.5098 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.602837 | 0.425 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.417 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0027479 | -1.2259852E-02 | -1.635188E-03 | -1.4416159E-02 | 1.5492443E-02 | -8.453394E-03 | 4.970619E-03 | -2.886112E-03 |
| 3 | 8.6438 | -1.0237028E-02 | -4.5259998E-02 | 3.3096286E-02 | 2.478728E-03 | -1.4221174E-02 | 3.278532E-03 | -1.406688E-03 |
| 4 | 22.023 | 4.4692593E-02 | -2.91789E-02 | 1.1048294E-02 | 3.971712E-02 | -3.1319045E-02 | -5.919943E-03 | -2.612296E-03 |
| 5 | -1743.6 | -3.999149E-02 | 1.232825E-03 | -1.3967642E-01 | 7.0379225E-02 | 1.4740211E-02 | -1.4919542E-02 | 1.14996E-04 |
| 6 | -0.15314 | -1.3021914E-01 | 2.321729E-03 | -3.3216454E-02 | -3.0448187E-02 | 8.6982332E-02 | -3.1969116E-02 | 2.199001E-03 |
| 7 | -10.668 | -4.305134E-03 | 4.6071244E-02 | -1.320496E-01 | 1.9569076E-01 | -1.2631238E-01 | 3.3629867E-02 | 6.31569E-04 |
| 8 | 49.567 | 6.789214E-03 | -1.8546177E-02 | 7.2533722E-02 | -5.3676607E-02 | -3.298092E-03 | 2.3701832E-02 | -9.39694E-03 |
| 9 | -20.943 | -4.226972E-03 | -7.5054662E-02 | 1.2496556E-01 | -9.7096302E-02 | 4.2828466E-02 | -6.534831E-03 | -4.51849E-04 |
| 10 | -12.252 | 1.1104743E-01 | -2.9245259E-01 | 3.9624069E-01 | -4.3858062E-01 | 3.0443105E-01 | -1.1624757E-01 | 1.7754127E-02 |
| 11 | 41.979 | -1.0335226E-01 | 2.0960992E-01 | -2.6245658E-01 | 1.7457075E-01 | -6.5166787E-02 | 1.27E-02 | -9.95E-04 |
| 12 | -11.182 | -1.0335226E-01 | 3.0726087E-02 | -3.438363E-03 | -1.33379E-05 | 3.94E-05 | 2.48E-06 | -7.08E-07 |
| 13 | -4.8348 | -1.293307E-01 | 1.5734564E-02 | -2.67149E-03 | 1.83597E-04 | 3.26E-06 | -6.07E-07 | -1.85E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.887 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
