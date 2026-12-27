# Miniature camera lens, 7 elements, 4.25 mm, f/1.47

- lens: US11169363B2/example-4
- source: US11169363B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 1.47
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 7
elements and 14 aspheric surfaces. The focal length is 4.25 mm at f/1.47, with a half field of 39.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7322 | 0.24 | 1.65 / 21.54 | element 1, asphere |
| 2 | 1.4248 | 0.385 | air | asphere |
| 3 | infinity | -0.35 | air | stop |
| 4 | 1.7448 | 0.8601 | 1.544 / 55.57 | element 2, asphere |
| 5 | 49.1586 | 0.0552 | air | asphere |
| 6 | 6.7059 | 0.24 | 1.671 / 19.24 | element 3, asphere |
| 7 | 4.2849 | 0.26 | air | asphere |
| 8 | infinity | 0.3115 | air |  |
| 9 | 5.6525 | 0.24 | 1.671 / 19.24 | element 4, asphere |
| 10 | 5.8321 | 0.2276 | air | asphere |
| 11 | -2.57 | 0.4406 | 1.544 / 55.57 | element 5, asphere |
| 12 | -1.7007 | 0.0249 | air | asphere |
| 13 | 3.0495 | 0.3698 | 1.65 / 21.54 | element 6, asphere |
| 14 | 3.4639 | 0.6418 | air | asphere |
| 15 | 13.0684 | 0.3516 | 1.544 / 55.57 | element 7, asphere |
| 16 | 1.9392 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.2333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.169617 | -2.920082E-02 | -2.646636E-02 | 2.955716E-02 | -2.854058E-02 | 1.124635E-02 | -1.502903E-03 | 0 |
| 2 | -1.440092 | -5.065954E-02 | -4.463808E-02 | 6.550671E-02 | -5.416895E-02 | 2.031825E-02 | -2.758358E-03 | 0 |
| 4 | -0.5343969 | -2.313812E-02 | -3.22784E-02 | 5.723221E-02 | -2.798194E-02 | 5.02913E-03 | 0 | 0 |
| 5 | -90 | -1.464731E-01 | 1.874526E-01 | -1.17758E-01 | 4.221809E-02 | -7.533961E-03 | 4.580688E-04 | 0 |
| 6 | -90 | -1.734249E-01 | 2.740077E-01 | -1.790364E-01 | 3.770935E-02 | 1.34865E-02 | -5.546684E-03 | 0 |
| 7 | -68.40627 | 2.010622E-02 | 4.681424E-03 | 7.684808E-02 | -9.807015E-02 | 5.062676E-02 | -6.214777E-03 | 0 |
| 9 | -4.10993 | -1.517067E-01 | 1.229672E-01 | -2.247065E-01 | 1.849384E-01 | -7.75744E-02 | 6.126011E-03 | 4.608985E-03 |
| 10 | -1.032978 | -1.267171E-01 | 6.317504E-02 | -6.360875E-02 | -4.444152E-03 | 3.392456E-02 | -1.857417E-02 | 3.331079E-03 |
| 11 | -13.08324 | -8.026625E-02 | 7.833934E-02 | -8.295078E-02 | 4.494801E-02 | -8.94011E-03 | 0 | 0 |
| 12 | -1.033795 | -1.049964E-01 | 2.19135E-01 | -3.425971E-01 | 3.050936E-01 | -1.518859E-01 | 4.031415E-02 | -4.421961E-03 |
| 13 | -34.30436 | 3.026791E-02 | -9.540884E-02 | 6.819605E-02 | -2.673413E-02 | 4.477604E-03 | -1.84641E-04 | -6.135129E-06 |
| 14 | -22.40225 | 1.287661E-02 | -7.473049E-02 | 5.769516E-02 | -2.4777E-02 | 5.724534E-03 | -6.630462E-04 | 3.057115E-05 |
| 15 | 15.41335 | -2.488695E-01 | 1.024526E-01 | -3.24035E-02 | 8.8401E-03 | -1.587101E-03 | 1.549099E-04 | -6.291312E-06 |
| 16 | -7.65355 | -1.424096E-01 | 6.78342E-02 | -2.29828E-02 | 5.106979E-03 | -6.832286E-04 | 4.895172E-05 | -1.429839E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.055 | mm | 0.0282 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 3.53 | mm | 0.0706 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.941521). The patent means something else, or the number was misread.
