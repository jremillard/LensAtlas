# Miniature camera lens, 4 elements, 3 mm, f/2.64

- lens: US8908082B2/embodiment-4
- source: US8908082B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.64
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 3 mm at
f/2.64.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.136 | 0.365 | 1.536228 / 53.84 | 3 in the patent, element 1, asphere |
| 3 | -172.13 | 0.08 | air | 4 in the patent, asphere |
| 4 | -1.351 | 0.3 | 1.639891 / 23.63 | 5 in the patent, element 2, asphere |
| 5 | -3.235 | 0.08 | air | 6 in the patent, asphere |
| 6 | 2.849 | 0.45 | 1.536228 / 53.84 | 7 in the patent, element 3, asphere |
| 7 | -6.367 | 0.929 | air | 8 in the patent, asphere |
| 8 | -3.033 | 0.3 | 1.536228 / 53.84 | 9 in the patent, element 4, asphere |
| 9 | 1.66 | 0.2 | air | 10 in the patent, asphere |
| 10 | infinity | 0.23 | 1.51633 / 64.14 | 11 in the patent |
| 11 | infinity | 0.272 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.1413825 | -1.3503046E-01 | 1.5761374E+00 | -3.5506684E+00 | 1.7536923E+00 | 5.1380606E+00 | -5.7846922E+00 | -7.7399666E+00 |
| 3 | 0 | -1.1743467E-01 | 9.162032E-01 | -4.9679638E+00 | 1.171666E+01 | -1.3919687E+01 | 4.0816701E+00 | 1.8004068E+00 |
| 4 | 0 | 5.8780175E-03 | 6.394349E-01 | 6.8345975E-01 | -3.3923984E+00 | 2.8135266E+00 | 1.4167893E+01 | -3.5705608E+01 |
| 5 | 0 | -1.2545631E-01 | 1.5167715E+00 | -2.0973257E+00 | 1.2364342E-01 | 5.9556622E+00 | -2.8125153E+00 | -8.5109313E+00 |
| 6 | -11.000009 | -1.8170104E-01 | 1.1866757E+00 | -3.7487709E+00 | 5.1241161E+00 | -1.523273E+00 | -2.012331E+00 | 1.4432547E+00 |
| 7 | 5.3387936 | -7.0760685E-03 | -1.2015574E-01 | -4.0846597E-02 | -1.2665135E-01 | 6.5411669E-01 | -4.9701078E-01 | -1.6688994E-01 |
| 8 | 0 | 3.9025041E-01 | -2.789901E+00 | 3.5196561E+00 | -1.8316614E+00 | -8.9288531E-01 | 2.4315582E-01 | 1.3641001E+00 |
| 9 | -11 | 2.9580196E-02 | -8.7580076E-01 | 9.3075821E-01 | -3.9589102E-01 | 1.2287868E-02 | 1.5629179E-02 | 4.5319703E-02 |

| surface | A10 |
|---|---|
| 2 | 7.24869E+00 |
| 3 | 1.6935799E-01 |
| 4 | 2.3930657E+01 |
| 5 | 6.7170088E+00 |
| 6 | -1.3142869E-01 |
| 7 | 5.5154123E-01 |
| 8 | -6.4213737E-01 |
| 9 | -2.2600383E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful:** on the axis the light spot is about 0.07 mm at the printed F-number; the other
  embodiments have 0.003 to 0.01 mm. The aspheric terms agree with the text. A misprint in the
  patent is possible, but no repair is certain.
- The patent gives a plane at the vertex of element 1, then the aperture stop 0.1 mm behind it, then
  element 1 0.1 mm back. So the stop is a ring around element 1, 0.1 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
