# Wide-angle lens, 5 elements, 2.82 mm, f/2.4

- lens: US11668898B2/embodiment-9
- source: US11668898B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.82
- f_number: 2.4
- half_field_deg: 47.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.82 mm at f/2.4, with a half field of 47.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.167 | air | stop |
| 2 | 1.039 | 0.297 | 1.544 / 56 | element 1, asphere |
| 3 | 2.168 | 0.194 | air | asphere |
| 4 | -14.032 | 0.252 | 1.544 / 56 | element 2, asphere |
| 5 | -4.102 | -0.012 | air | asphere |
| 6 | infinity | 0.189 | air |  |
| 7 | -4.235 | 0.305 | 1.705 / 14 | element 3, asphere |
| 8 | 60.964 | 0.25 | air | asphere |
| 9 | 5.479 | 0.411 | 1.566 / 37.4 | element 4, asphere |
| 10 | -3.562 | 0.507 | air | asphere |
| 11 | 2.476 | 0.494 | 1.55 / 50 | element 5, asphere |
| 12 | 0.944 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.277 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.197 | 1.2531E+00 | -4.059E+00 | 1.4646E+01 | -3.4418E+01 | 4.6549E+01 | -2.3286E+01 | 0 |
| 3 | 0 | 5.1316E-02 | 4.1429E-01 | -4.6435E+00 | 3.2379E+01 | -1.1233E+02 | 1.8386E+02 | -7.9159E+01 |
| 4 | 0 | -1.7054E-01 | 2.6972E-01 | -4.7899E+00 | 2.9818E+01 | -9.1919E+01 | 1.3636E+02 | -4.9477E+01 |
| 5 | 0 | -1.6746E-01 | -3.7239E+00 | 6.8214E+01 | -6.9368E+02 | 4.2454E+03 | -1.5966E+04 | 3.6188E+04 |
| 7 | 0 | -6.1553E-01 | 1.5485E+00 | -7.8583E+00 | 2.5508E+01 | -6.1822E+01 | 1.4019E+02 | -3.0764E+02 |
| 8 | 0 | -5.6837E-01 | 1.5768E+00 | -5.0209E+00 | 1.3967E+01 | -3.2221E+01 | 5.5209E+01 | -6.1193E+01 |
| 9 | 0 | -5.0917E-01 | 1.1734E+00 | -3.0171E+00 | 7.1499E+00 | -1.181E+01 | 1.24E+01 | -7.8988E+00 |
| 10 | 4.1397 | -4.3761E-01 | 9.1711E-01 | -1.884E+00 | 3.2997E+00 | -3.4552E+00 | 2.103E+00 | -7.4182E-01 |
| 11 | 0 | -8.7377E-01 | 5.4455E-01 | -6.1818E-02 | -8.299E-02 | 4.9013E-02 | -1.3113E-02 | 1.9524E-03 |
| 12 | -4.411 | -3.158E-01 | 2.7888E-01 | -1.678E-01 | 6.5399E-02 | -1.6128E-02 | 2.3903E-03 | -1.9237E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -4.5321E+04 | 2.4102E+04 |
| 7 | 4.8228E+02 | -3.6207E+02 |
| 8 | 3.8086E+01 | -1.0029E+01 |
| 9 | 2.7666E+00 | -4.0604E-01 |
| 10 | 1.4147E-01 | -1.1304E-02 |
| 11 | -1.568E-04 | 5.3175E-06 |
| 12 | 6.3662E-06 | 5.7088E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.56 | mm | 0.0845 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
