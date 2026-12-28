# Wide-angle lens, 4 elements, 0.92 mm, f/2.06

- lens: US11307385B2/embodiment-4
- source: US11307385B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.92
- f_number: 2.06
- half_field_deg: 52.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.92 mm at f/2.06, with a half field of 52.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.109 | 0.263 | 1.545 / 56.1 | element 1, asphere |
| 2 | -2.498 | 0.824 | air | asphere |
| 3 | infinity | 0.062 | air | stop |
| 4 | 168.308 | 0.222 | 1.584 / 28.2 | element 2, asphere |
| 5 | 1.413 | 0.068 | air | asphere |
| 6 | 0.667 | 0.752 | 1.544 / 56 | element 3, asphere |
| 7 | -0.426 | -0.224 | air | asphere |
| 8 | infinity | 0.254 | air |  |
| 9 | 8.318 | 0.313 | 1.68 / 18.4 | element 4, asphere |
| 10 | 0.591 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.473 | 7.7894E-01 | -1.0343E+00 | 1.1076E+00 | -6.9955E-01 | 2.3139E-01 | -9.6487E-03 | -1.4488E-02 |
| 2 | -38.63 | 1.4909E+00 | -2.4302E+00 | 7.3277E+00 | -2.3622E+01 | 5.3906E+01 | -6.1455E+01 | 2.5594E+01 |
| 4 | -22.051 | -2.2211E+00 | 1.0964E+01 | -1.2713E+02 | 5.7042E+02 | -1.5514E+03 | 0 | 0 |
| 5 | 0.44821 | -3.8818E+00 | 1.1926E+01 | -5.7363E+00 | -3.827E+02 | 2.0656E+03 | -3.5971E+03 | 0 |
| 6 | -2.6281 | -1.3091E+00 | 7.9983E+00 | -2.9651E+01 | 5.9436E+01 | -4.8599E+01 | 0 | 0 |
| 7 | -5.7027 | -1.2081E+00 | 9.2416E-01 | 1.7223E+01 | -9.1033E+01 | 1.8832E+02 | -1.4289E+02 | 0 |
| 9 | -90 | 1.7782E+00 | -3.361E+01 | 2.2332E+02 | -9.3864E+02 | 2.3179E+03 | -2.9644E+03 | 1.4911E+03 |
| 10 | -6.947 | -3.7501E-02 | -3.8623E+00 | 1.848E+01 | -4.8676E+01 | 7.6874E+01 | -6.5302E+01 | 2.2511E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.92 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.63 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.95 | mm | 0.0076 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
