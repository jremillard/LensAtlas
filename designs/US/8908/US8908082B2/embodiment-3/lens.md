# Miniature camera lens, 4 elements, 3 mm, f/2.64

- lens: US8908082B2/embodiment-3
- source: US8908082B2
- example: Embodiment 3, in text.md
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
| 2 | 1.122 | 0.358 | 1.536228 / 53.84 | 3 in the patent, element 1, asphere |
| 3 | 29.037 | 0.08 | air | 4 in the patent, asphere |
| 4 | -1.282 | 0.3 | 1.639891 / 23.63 | 5 in the patent, element 2, asphere |
| 5 | -2.468 | 0.08 | air | 6 in the patent, asphere |
| 6 | 3.303 | 0.45 | 1.536228 / 53.84 | 7 in the patent, element 3, asphere |
| 7 | -6.04 | 1.004 | air | 8 in the patent, asphere |
| 8 | -1.73 | 0.3 | 1.536228 / 53.84 | 9 in the patent, element 4, asphere |
| 9 | 2.524 | 0.2 | air | 10 in the patent, asphere |
| 10 | infinity | 0.357 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.8251168 | -1.494892E-01 | 1.6830158E+00 | -3.983508E+00 | 2.1180103E+00 | 6.0512501E+00 | -6.745674E+00 | -1.0696916E+01 |
| 3 | 0 | -1.2897269E-01 | 9.1595373E-01 | -5.1197681E+00 | 1.1771381E+01 | -1.3998553E+01 | 4.806087E+00 | 2.666595E+00 |
| 4 | 0 | 3.0632027E-04 | 6.7906827E-01 | 5.8990036E-01 | -3.3402935E+00 | 3.1466479E+00 | 1.4477557E+01 | -3.6139358E+01 |
| 5 | 0 | -1.2071988E-01 | 1.6694891E+00 | -2.1712088E+00 | -4.1057908E-02 | 6.1149645E+00 | -2.6344287E+00 | -8.6875854E+00 |
| 6 | -11.000009 | -1.6956326E-01 | 1.3130779E+00 | -3.9242623E+00 | 5.1528121E+00 | -1.5958174E+00 | -1.9787621E+00 | 1.6301664E+00 |
| 7 | 8.6746117 | -1.4561565E-02 | -5.75919E-02 | -1.7545563E-01 | -4.1444629E-02 | 8.1493181E-01 | -6.4869533E-01 | -4.1678833E-01 |
| 8 | 0 | 5.6321635E-01 | -3.308594E+00 | 4.3763369E+00 | -2.4558146E+00 | -8.6899727E-01 | 3.62247E-01 | 1.4794709E+00 |
| 9 | -10.9999996 | 1.3748001E-01 | -1.2478992E+00 | 1.2256274E+00 | -4.6142447E-01 | -8.1108082E-03 | 2.5612777E-02 | 5.4715841E-02 |

| surface | A10 |
|---|---|
| 2 | 1.0629136E+01 |
| 3 | -2.0469411E+00 |
| 4 | 2.3302587E+01 |
| 5 | 6.5689483E+00 |
| 6 | -2.6341821E-01 |
| 7 | 7.8863187E-01 |
| 8 | -7.3157925E-01 |
| 9 | -2.8539137E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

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
