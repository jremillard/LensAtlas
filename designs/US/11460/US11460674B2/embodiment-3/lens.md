# Miniature camera lens, 5 elements, 3.527 mm, f/1.65

- lens: US11460674B2/embodiment-3
- source: US11460674B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.527
- f_number: 1.65
- half_field_deg: 39.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.527 mm at f/1.65, with a half field of 39.15 degrees.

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
- Half field: 39.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.42 | air | stop in the patent, stop |
| 2 | 1.375 | 0.709 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 9.721 | 0.054 | air | 2 in the patent, asphere |
| 4 | -25.365 | 0.214 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 6.262 | 0.356 | air | 4 in the patent, asphere |
| 6 | -8.48 | 0.24 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -12.764 | 0.332 | air | 6 in the patent, asphere |
| 8 | -6.881 | 0.763 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.17 | 0.338 | air | 8 in the patent, asphere |
| 10 | -19.652 | 0.305 | 1.5236 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.177 | 0.374 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.395 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.41524 | -3.7323E-02 | 1.5328E-01 | -6.3382E-01 | 1.3594E+00 | -1.7131E+00 | 1.1645E+00 | -3.4574E-01 |
| 3 | 17.013 | -5.2328E-02 | 1.2435E-01 | -3.4207E-01 | 8.0372E-01 | -1.2113E+00 | 8.8423E-01 | -2.4608E-01 |
| 4 | -90 | -6.5895E-05 | 1.3459E-01 | -1.4158E-01 | 8.0212E-02 | -4.1589E-02 | 9.3035E-03 | 3.7184E-02 |
| 5 | 49.314 | 5.0611E-02 | 9.8079E-02 | -6.2987E-01 | 2.518E+00 | -5.2303E+00 | 5.3783E+00 | -2.1354E+00 |
| 6 | 57.157 | -1.4283E-01 | -2.4914E-01 | 2.9905E-01 | 9.0095E-02 | -1.1366E+00 | 1.303E+00 | -4.0178E-01 |
| 7 | -89.997 | -7.536E-02 | -3.9032E-01 | 9.9606E-01 | -1.6982E+00 | 1.7987E+00 | -1.0992E+00 | 3.3096E-01 |
| 8 | -90.016 | 7.3501E-03 | -1.2932E-01 | 2.0409E-01 | -1.8202E-01 | 9.9163E-02 | -3.4615E-02 | 5.7585E-03 |
| 9 | -0.85942 | 1.7733E-01 | -2.0007E-01 | 1.7198E-01 | -5.11E-02 | -5.7533E-03 | 5.6584E-03 | -7.9715E-04 |
| 10 | 71.307 | -3.1137E-01 | 2.2365E-01 | -8.6498E-02 | 2.1981E-02 | -3.6157E-03 | 3.4488E-04 | -1.427E-05 |
| 11 | -7.3654 | -1.7113E-01 | 1.1953E-01 | -5.6957E-02 | 1.7255E-02 | -3.2347E-03 | 3.3522E-04 | -1.4383E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.527 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.15 deg | 2.95 | mm | 0.059 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
