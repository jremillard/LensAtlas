# Miniature camera lens, 5 elements, 2.83 mm, f/2.53

- lens: US9182572B2/embodiment-7
- source: US9182572B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.53
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.83 mm at f/2.53, with a half field of 44.8 degrees.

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
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.077 | air | stop |
| 2 | 1.601 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | -69.318 | 0.225 | air | asphere |
| 4 | -1.278 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.958 | 0.051 | air | asphere |
| 6 | 2.087 | 0.313 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.442 | 0.415 | air | asphere |
| 8 | -0.651 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.998 | 0.03 | air | asphere |
| 10 | 0.998 | 0.741 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.012 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6905 | -6.4564E-02 | 7.2762E-01 | -7.2977E+00 | 2.9486E+01 | -6.3586E+01 | 5.1458E+01 | 0 |
| 3 | -99 | -1.933E-01 | -1.5072E+00 | 8.6272E+00 | -3.6651E+01 | 7.3079E+01 | -5.358E+01 | 0 |
| 4 | -0.89218 | -5.9484E-02 | -1.8177E+00 | 1.067E+01 | -3.3778E+01 | 5.4542E+01 | -1.9627E+01 | -2.0375E+01 |
| 5 | -4.8464 | -1.3097E-02 | -2.6793E+00 | 1.3673E+01 | -3.2307E+01 | 4.1299E+01 | -2.6284E+01 | 6.0812E+00 |
| 6 | -3.6524 | 1.6124E-01 | -1.5958E+00 | 4.591E+00 | -6.8176E+00 | 4.6454E+00 | -4.9996E-01 | -9.4569E-01 |
| 7 | -98.889 | 3.6286E-01 | -1.6917E-01 | -2.7215E+00 | 8.1136E+00 | -1.0459E+01 | 6.5332E+00 | -1.6185E+00 |
| 8 | -5.3082 | 1.1467E-01 | 3.2026E-01 | -1.599E+00 | 1.7486E+00 | -2.6871E-01 | -4.0205E-01 | 1.2012E-01 |
| 9 | -5.4845 | -1.0761E-01 | 8.1471E-01 | -1.8406E+00 | 2.013E+00 | -1.0723E+00 | 2.5163E-01 | -1.6988E-02 |
| 10 | -8.6389 | -1.7309E-01 | 1.1913E-01 | -1.3134E-01 | 9.3423E-02 | -3.3191E-02 | 5.7334E-03 | -3.8846E-04 |
| 11 | -4.9341 | -9.1099E-02 | 4.327E-02 | -2.0652E-02 | 6.6096E-03 | -1.3003E-03 | 1.3913E-04 | -5.9983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.92 | mm | 0.0554 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
