# Miniature camera lens, 5 elements, 3.65 mm, f/2.09

- lens: US11092785B2/embodiment-3
- source: US11092785B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.65
- f_number: 2.09
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.65 mm
at f/2.09, with a half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.307 | 0.599 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.903 | 0.119 | air | asphere |
| 4 | -66.205 | 0.189 | 1.686 / 18.4 | element 2, asphere |
| 5 | 6.348 | 0.145 | air | asphere |
| 6 | infinity | 0.142 | air |  |
| 7 | infinity | 0.336 | 1.584 / 28.2 | element 3, asphere |
| 8 | infinity | 0.407 | air | asphere |
| 9 | 8.122 | 0.38 | 1.584 / 28.2 | element 4, asphere |
| 10 | -136.799 | 0.329 | air | asphere |
| 11 | 2.881 | 0.659 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.375 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11083 | -3.2358E-02 | 1.4153E-01 | -6.2798E-01 | 1.3488E+00 | -1.7667E+00 | 1.2144E+00 | -3.905E-01 |
| 3 | 8.6902 | -1.0203E-01 | -1.4048E-01 | 9.9413E-01 | -3.1368E+00 | 5.2985E+00 | -4.7561E+00 | 1.7284E+00 |
| 4 | -99 | -1.158E-01 | 1.9775E-01 | 1.236E+00 | -5.0795E+00 | 9.5976E+00 | -9.1758E+00 | 3.5453E+00 |
| 5 | -30.83 | -4.5097E-02 | 4.0953E-01 | -2.7712E-02 | 5.6301E-02 | -1.3529E+00 | 3.0989E+00 | -1.8498E+00 |
| 7 | 0 | -2.9675E-01 | 1.9362E-01 | -1.1338E+00 | 5.0058E+00 | -1.2171E+01 | 1.4871E+01 | -6.9481E+00 |
| 8 | 0 | -1.9953E-01 | -4.3834E-01 | 2.3963E+00 | -7.8381E+00 | 1.6256E+01 | -2.0982E+01 | 1.6159E+01 |
| 9 | -12.33 | 4.6278E-02 | -3.8049E-01 | 7.6774E-01 | -1.6252E+00 | 2.3222E+00 | -2.1876E+00 | 1.268E+00 |
| 10 | 99 | -2.5082E-02 | 3.5453E-02 | -1.4353E-01 | 1.5042E-01 | -1.172E-01 | 7.1978E-02 | -2.7405E-02 |
| 11 | -4.3392 | -3.7432E-01 | 2.2809E-01 | -9.1928E-02 | 3.2008E-02 | -8.9586E-03 | 1.7432E-03 | -2.1298E-04 |
| 12 | -0.9767 | -3.5377E-01 | 2.3906E-01 | -1.3348E-01 | 5.2189E-02 | -1.348E-02 | 2.2114E-03 | -2.1904E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -6.5579E+00 | 1.0278E+00 |
| 9 | -3.9557E-01 | 5.0132E-02 |
| 10 | 5.459E-03 | -4.3585E-04 |
| 11 | 1.4586E-05 | -4.2711E-07 |
| 12 | 1.1877E-05 | -2.6998E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.43 | mm | 0.0674 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.13 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.81 | mm | 0.0465 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
