# Miniature camera lens, 3 elements, 2.22 mm, f/2.46

- lens: US11366292B2/embodiment-1
- source: US11366292B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- f_number: 2.46
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.22 mm at f/2.46, with a half field of
38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.505 | air | stop in the patent, stop |
| 2 | 3.431 | 0.523 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -1.615 | 0.495 | air | 2 in the patent, asphere |
| 4 | -0.661 | 0.23 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -1.212 | 0.244 | air | 4 in the patent, asphere |
| 6 | 1.03 | 0.976 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | 2.243 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.352 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -99 | 9.6385E-02 | -4.177E+00 | 5.7666E+01 | -6.1344E+02 | 4.0917E+03 | -1.705E+04 | 4.3082E+04 |
| 3 | -47.867 | -1.6839E+00 | 1.0088E+01 | -8.2284E+01 | 6.248E+02 | -3.8078E+03 | 1.6116E+04 | -4.1503E+04 |
| 4 | -5.9175 | -1.5811E+00 | 5.2063E-01 | 6.9548E+01 | -6.6453E+02 | 3.8669E+03 | -1.4068E+04 | 3.0588E+04 |
| 5 | -22.397 | -1.7566E+00 | 7.8782E+00 | -4.1596E+01 | 2.3397E+02 | -9.2298E+02 | 2.4321E+03 | -4.0631E+03 |
| 6 | -6.5495 | -1.1006E-02 | -7.91E-01 | 2.9317E+00 | -6.113E+00 | 8.1176E+00 | -6.9008E+00 | 3.6178E+00 |
| 7 | -1.0842 | 2.4442E-01 | -1.0848E+00 | 1.9041E+00 | -2.0619E+00 | 1.4374E+00 | -6.4157E-01 | 1.7649E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.0461E+04 | 3.616E+04 |
| 3 | 5.4297E+04 | -2.3278E+04 |
| 4 | -3.6378E+04 | 1.8261E+04 |
| 5 | 3.8416E+03 | -1.5532E+03 |
| 6 | -1.0626E+00 | 1.3341E-01 |
| 7 | -2.7193E-02 | 1.7921E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.00888 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.6 deg | 1.814 | mm | 0.0363 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
