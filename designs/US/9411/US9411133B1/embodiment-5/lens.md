# Miniature camera lens, 5 elements, 5.45 mm, f/2.6

- lens: US9411133B1/embodiment-5
- source: US9411133B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 2.6
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.45 mm at f/2.6, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.555 | 0.691 | 1.544 / 55.9 | element 1, asphere |
| 2 | -12.292 | 0.03 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 25.602 | 0.453 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.303 | 0.464 | air | asphere |
| 6 | 10.423 | 0.285 | 1.64 / 23.3 | element 3, asphere |
| 7 | 7.364 | 0.697 | air | asphere |
| 8 | -2.296 | 0.397 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.045 | 0.035 | air | asphere |
| 10 | 1.143 | 0.277 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.052 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.93 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.070607 | -1.8074E-02 | 4.5793E-02 | -4.3725E-02 | -3.9741E-02 | 8.3236E-02 | -3.9467E-02 | 0 |
| 2 | -90 | -4.4797E-02 | 1.4916E-01 | -8.3454E-02 | -2.1656E-02 | 3.9725E-02 | -2.0521E-02 | 0 |
| 4 | -90 | -1.1297E-01 | 2.0929E-01 | 3.6529E-02 | -2.5008E-01 | 1.9812E-01 | -5.3635E-02 | 0 |
| 5 | -9.5894 | -9.8813E-02 | 2.0368E-01 | -2.5154E-01 | 5.8187E-01 | -6.3252E-01 | 2.7378E-01 | 0 |
| 6 | -16.168 | -3.312E-01 | 5.6082E-01 | -1.7866E+00 | 4.9038E+00 | -6.5868E+00 | 4.2475E+00 | -1.0962E+00 |
| 7 | 9.1633 | -1.6747E-01 | 2.1723E-01 | -1.4581E-01 | 5.9995E-01 | -6.3156E-01 | 1.7956E-01 | 0 |
| 8 | -90 | -1.0782E-01 | 1.4456E-01 | -7.1287E-02 | 3.5977E-02 | -2.5216E-02 | 1.0184E-02 | -1.4878E-03 |
| 9 | 0.76147 | 2.225E-02 | -1.4888E-01 | 2.8522E-01 | -2.0153E-01 | 6.9552E-02 | -1.1625E-02 | 7.3728E-04 |
| 10 | -9.7891 | -3.522E-01 | 9.7831E-02 | 4.0737E-02 | -2.4635E-02 | 4.6343E-03 | -3.6803E-04 | 1.1138E-05 |
| 11 | -6.0318 | -2.7516E-01 | 1.5583E-01 | -6.5002E-02 | 1.9346E-02 | -4.4485E-03 | 8.4115E-04 | -7.4558E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -40.69 | mm | 0.326 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.41 | mm | 0.147 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 419.32 | mm | 3.35 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: refractive indices,
  Abbe numbers.
- **Doubtful value** `f_element5` (calculated 457.94): nearly powerless element; printed 419.32, the
  table gives 457.9.
