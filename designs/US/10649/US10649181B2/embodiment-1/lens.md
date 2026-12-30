# Miniature camera lens, 6 elements, 3.848 mm, f/2

- lens: US10649181B2/embodiment-1
- source: US10649181B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.848
- f_number: 2
- half_field_deg: 42.385
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.848 mm at f/2, with a half field of
42.385 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.22 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.385 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.975 | 0.279 | 1.5181 / 56.3 | element 1, asphere |
| 2 | 2.182 | 0.111 | air | asphere |
| 3 | 2.364 | 0.486 | 1.514 / 56.8 | element 2, asphere |
| 4 | 10.153 | 0.309 | air | asphere |
| 5 | 17.418 | 0.235 | 1.5608 / 22.53 | element 3, asphere |
| 6 | 17.333 | 0.254 | air | asphere |
| 7 | -3.061 | 0.58 | 1.7057 / 70 | element 4, asphere |
| 8 | -1.615 | 0.079 | air | asphere |
| 9 | -1.512 | 0.359 | 1.6976 / 25.6 | element 5, asphere |
| 10 | -4.21 | 0.221 | air | asphere |
| 11 | 1.359 | 0.822 | 1.7099 / 38.29 | element 6, asphere |
| 12 | 1.356 | 0.746 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49984 | -1.0261876E-02 | 5.098111E-03 | -1.3740345E-02 | 1.3330858E-02 | -9.496032E-03 | 3.36178E-03 | -4.86928E-04 |
| 2 | 0.10441 | -2.8674603E-02 | -2.854909E-03 | 2.509949E-03 | -2.459392E-03 | -9.65373E-03 | 6.215008E-03 | -2.419316E-03 |
| 3 | -7.7076 | 2.7797742E-02 | -4.5575133E-02 | -4.72687E-03 | 3.3448458E-02 | -6.5646517E-02 | 3.0079517E-02 | -6.414558E-03 |
| 4 | 25.193 | -5.0928043E-02 | -3.3714863E-02 | -3.2421811E-02 | 5.3453198E-02 | -6.1540624E-02 | 2.4835103E-02 | -8.08482E-04 |
| 5 | 0 | -8.675321E-02 | -4.237568E-02 | -5.2924588E-02 | -4.370682E-03 | 2.7123344E-02 | 3.724902E-03 | -2.124734E-03 |
| 6 | 0 | -4.8174928E-02 | 4.4079592E-02 | -1.4293627E-01 | 1.4887612E-01 | -8.8240578E-02 | 2.062285E-02 | 8.17219E-04 |
| 7 | 3.9058 | -3.0125471E-02 | 3.5067374E-02 | 6.7228619E-02 | -5.684778E-02 | -1.1407328E-02 | 2.1832609E-02 | -4.397619E-03 |
| 8 | -0.27298 | 9.816941E-03 | -3.7764199E-02 | 5.4680601E-02 | -3.7467943E-02 | 1.5912994E-02 | -2.504669E-03 | 2.39654E-04 |
| 9 | -7.1564 | 1.5198649E-02 | -1.8961598E-01 | 3.6455536E-01 | -4.3534291E-01 | 3.0356217E-01 | -1.1059359E-01 | 1.5994556E-02 |
| 10 | -3.4089 | -1.55072E-01 | 2.4362361E-01 | -2.5718309E-01 | 1.7095068E-01 | -6.3912576E-02 | 1.23E-02 | -9.64E-04 |
| 11 | -7.1288 | -1.55072E-01 | 3.0404702E-02 | -2.067267E-03 | -2.67914E-04 | 1.32E-05 | 7.2E-06 | -6.69E-07 |
| 12 | -5.172 | -1.1228313E-01 | 1.7094008E-02 | -2.942219E-03 | 3.04014E-04 | -1.69E-05 | 4.41E-07 | -8.47E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.848 | mm | 0.0154 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
- Unclear: the patent prints the same A4 for surfaces 10 and 11, to the last digit, in every
  embodiment of this family. One of them must be a copying fault, most likely the one of surface 11,
  and the true value is lost. The table is kept as printed; light from the edge of the field is not
  focused sharply.
