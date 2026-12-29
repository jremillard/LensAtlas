# Miniature camera lens, 6 elements, 2.16 mm

- lens: US9423594B2/example-2
- source: US9423594B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 2.8
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 10 aspheric surfaces. The focal length is
2.16 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0325 | 1.03 | 1.53385 / 53.84 | element 1 |
| 2 | -5.3465 | 0.07 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.3398 | 0.84 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.8334 | 0.08 | air | asphere |
| 6 | -1.6442 | 0.26 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 11.9546 | 0.59 | air | asphere |
| 8 | -0.4769 | 0.34 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.6706 | 0.07 | air | asphere |
| 10 | 3.3301 | 0.46 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -1.6631 | 0.07 | air | asphere |
| 12 | 2.5557 | 0.26 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.0527 | 0.2 | air | asphere |
| 14 | infinity | 0.14 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -22.254331 | -8.296425E-02 | 5.8012406E-01 | -1.3880219E+00 | 1.417509E+00 | -4.240308E-01 | -2.4325307E+00 | 5.2591035E+00 |
| 5 | -0.50243464 | 1.7562297E-01 | -9.4256775E-02 | 3.1305863E-01 | -7.6929597E-01 | -4.5087924E-01 | 2.869038E-01 | -9.4503071E-01 |
| 6 | -9.605655 | 1.6933839E-01 | -4.1371889E-01 | 2.078441E-01 | -1.104151E+00 | -6.0082104E-01 | 1.5003401E+00 | 1.3353114E-01 |
| 7 | -7.8645514 | 2.1285311E-02 | -2.1963719E-01 | 1.130033E+00 | -3.3204324E+00 | 3.6811758E+00 | -1.3173951E+00 | -1.6884701E-01 |
| 8 | -1.062750709 | -2.0519749E-01 | 2.3675714E+00 | -8.1928179E+00 | 1.7025675E+01 | -1.7870968E+01 | 6.7234244E+00 | 3.1579545E+00 |
| 9 | -1.35355724 | -3.819003E-01 | 1.611381E+00 | -4.6519419E+00 | 6.633496E+00 | -4.1607705E+00 | -3.7994339E-01 | 1.8563963E+00 |
| 10 | -1.89535009 | -3.7983565E-02 | -9.1944001E-02 | -1.9161514E-02 | -3.8145361E-03 | 7.5039531E-04 | 8.9495816E-04 | -2.3194459E-03 |
| 11 | 0 | 1.2603318E-01 | 1.2247164E-02 | -5.2411105E-03 | -5.1396127E-03 | -2.501476E-03 | -7.1839187E-04 | 1.0925089E-03 |
| 12 | -0.57941753 | 9.414571E-02 | -1.08728E+00 | 1.2472911E+00 | -4.6499603E-01 | -1.753475E-01 | 2.290713E-01 | -7.8055581E-02 |
| 13 | -11.000024 | 1.3637624E-01 | -4.7885629E-01 | 3.1642781E-01 | 1.0219628E-01 | -2.5838529E-01 | 1.4742108E-01 | -3.8895446E-02 |

| surface | A10 |
|---|---|
| 4 | -5.9308076E+00 |
| 5 | 3.5521844E+00 |
| 6 | 1.4229815E+00 |
| 7 | 7.8540546E-02 |
| 8 | -2.6937231E+00 |
| 9 | -5.6132405E-01 |
| 10 | -7.2329123E-03 |
| 11 | 2.2189818E-03 |
| 12 | 8.9845915E-03 |
| 13 | 4.3076485E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.00864 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.85 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
