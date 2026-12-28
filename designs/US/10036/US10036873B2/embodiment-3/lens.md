# Wide-angle lens, 6 elements, 2.41 mm, f/2.12

- lens: US10036873B2/embodiment-3
- source: US10036873B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 2.12
- half_field_deg: 49.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.41 mm at f/2.12, with a half field of 49.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.075 | 0.295 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.593 | 0.124 | air | asphere |
| 3 | 2.141 | 0.3 | 1.66 / 20.4 | element 2, asphere |
| 4 | 2.037 | 0.11 | air | asphere |
| 5 | infinity | 0.091 | air | stop |
| 6 | 11.46 | 0.514 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.31 | 0.03 | air | asphere |
| 8 | -3.187 | 0.27 | 1.66 / 20.4 | element 4, asphere |
| 9 | -100 | 0.337 | air | asphere |
| 10 | -1.194 | 0.88 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.65 | 0.04 | air | asphere |
| 12 | 1.881 | 0.499 | 1.633 / 23.4 | element 6, asphere |
| 13 | 0.723 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 2.1666E-01 | -2.6069E-01 | 4.5101E-01 | -7.0644E-01 | 6.6988E-01 | -3.5426E-01 | 7.8407E-02 |
| 2 | -90 | 5.0885E-01 | -1.0855E+00 | 2.2273E+00 | -4.0349E+00 | 4.5116E+00 | -2.7107E+00 | 6.7888E-01 |
| 3 | 4.7589 | 1.9857E-01 | -1.374E+00 | 5.0441E+00 | -1.6729E+01 | 3.2744E+01 | -3.3336E+01 | 1.3949E+01 |
| 4 | -25.682 | 4.1019E-01 | -1.3974E+00 | 3.9342E+00 | -1.5169E+00 | -4.685E+01 | 1.8173E+02 | -1.9439E+02 |
| 6 | -13.651 | -1.9968E-03 | -6.2848E-02 | -1.7559E+00 | 1.6342E+01 | -7.5981E+01 | 1.6702E+02 | -1.2797E+02 |
| 7 | -0.26979 | 1.9273E-01 | -3.8815E+00 | 2.3151E+01 | -9.3359E+01 | 2.2541E+02 | -2.9906E+02 | 1.6987E+02 |
| 8 | -6.6605 | -9.7498E-02 | -2.0956E+00 | 7.7468E+00 | -1.9571E+01 | 2.6479E+01 | -1.6551E+01 | 5.2671E+00 |
| 9 | -24.486 | -1.6623E-01 | -1.0534E-01 | 8.7608E-02 | 2.792E-01 | -7.9597E-01 | 7.5299E-01 | -1.9558E-01 |
| 10 | -0.58286 | -7.0786E-02 | 3.9143E-01 | -2.4296E+00 | 6.5122E+00 | -8.1916E+00 | 5.0788E+00 | -1.2416E+00 |
| 11 | -3.2563 | -4.2264E-01 | 3.1097E-01 | 1.1304E-01 | -8.3211E-01 | 1.0172E+00 | -4.9806E-01 | 8.7997E-02 |
| 12 | -0.17261 | -2.0252E-01 | 9.4968E-02 | -7.0732E-02 | 4.4653E-02 | -1.7928E-02 | 3.7139E-03 | -3.0111E-04 |
| 13 | -5.0411 | -5.8533E-02 | 6.4653E-03 | 4.3739E-03 | -2.4599E-03 | 5.2753E-04 | -5.5998E-05 | 2.5455E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.42 | mm | 0.187 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 416.81 | mm | 3.33 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 432.536): nearly afocal meniscus; rounding of the
  printed data alone spans 399 to 472 around 416.81.
