# Miniature camera lens, 4 elements, 3.432 mm, f/2.28

- lens: US9547154B2/embodiment-6
- source: US9547154B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.432
- f_number: 2.28
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.432 mm at
f/2.28, with a half field of 39.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5498 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.509818182 | 0.618 | 1.535 / 56.07 | element 1, stop, asphere |
| 3 | 8.53969299 | 0.329 | air | asphere |
| 4 | -6.014903199 | 0.354 | 1.535 / 56.07 | element 2, asphere |
| 5 | -1.984502862 | 0.116 | air | asphere |
| 6 | -1.059010347 | 0.4 | 1.642 / 22.46 | element 3, asphere |
| 7 | -4.151190913 | 0.209 | air | asphere |
| 8 | 1.152314669 | 0.971 | 1.535 / 56.07 | element 4, asphere |
| 9 | 1.5669645 | 0.174 | air | asphere |
| 10 | infinity | 0.61 | 1.517 / 64.13 |  |
| 11 | infinity | 0.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.91608 | -1.049827E-01 | 5.814123E-01 | -6.718107E+00 | 3.531928E+01 | -1.101217E+02 | 2.064916E+02 | -2.297285E+02 |
| 3 | -99 | -7.009159E-02 | 1.328381E-01 | -9.116008E-01 | 7.640451E-01 | 3.05178E+00 | -9.347255E+00 | 8.045808E+00 |
| 4 | 31.26612 | -1.451689E-01 | 6.303788E-01 | -1.132911E+01 | 6.805609E+01 | -2.379915E+02 | 4.983122E+02 | -6.30979E+02 |
| 5 | -7.965379 | -4.538029E-01 | 1.530283E+00 | -1.236917E+01 | 4.610285E+01 | -9.647195E+01 | 1.170989E+02 | -7.956394E+01 |
| 6 | -0.8303619 | -5.412535E-01 | 2.791713E+00 | -1.513262E+01 | 5.138291E+01 | -9.520918E+01 | 9.234444E+01 | -3.388934E+01 |
| 7 | -6.965851 | -1.203501E+00 | 3.66683E+00 | -8.896333E+00 | 1.655336E+01 | -2.064112E+01 | 1.655931E+01 | -8.186992E+00 |
| 8 | -11.87975 | -4.135674E-01 | 2.543691E-01 | -2.660257E-03 | -1.503202E-01 | 1.195738E-01 | -4.203653E-02 | 7.846661E-03 |
| 9 | -0.7017602 | -2.64281E-01 | 1.378942E-01 | -6.371856E-02 | 2.2458E-02 | -6.023087E-03 | 1.127358E-03 | -1.323108E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.385918E+02 | -3.506966E+01 |
| 3 | -1.221506E+00 | 1.406385E-01 |
| 4 | 4.48459E+02 | -1.380228E+02 |
| 5 | 2.631311E+01 | -3.193777E+00 |
| 6 | -1.040105E+01 | 8.371347E+00 |
| 7 | 2.273253E+00 | -2.718499E-01 |
| 8 | -7.498286E-04 | 2.899932E-05 |
| 9 | 8.321783E-06 | -2.161104E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.432 | mm | 0.0137 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.318 | mm | 0.0265 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.358 | mm | 0.0429 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.313 | mm | 0.0185 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.467 | mm | 0.0357 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.5498 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element3` (calculated -2.33246): the patent's element focal lengths are
  computed at its 555 nm reference wavelength, while the listed indices/Abbe numbers look like
  d-line values; the high-dispersion 1.642 element (fe3) differs by about 0.9%.
