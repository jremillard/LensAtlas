# Wide-angle lens, 6 elements, 1.06 mm, f/2.05

- lens: US12578548B2/example-5
- source: US12578548B2
- example: Example 5, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.06
- f_number: 2.05
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.06 mm at f/2.05, with a
half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.295 | 0.575 | 1.73 / 54.7 | element 1 |
| 2 | 2.847 | 1.373 | air |  |
| 3 | 7.887 | 0.749 | 1.54 / 56.0 | element 2, asphere |
| 4 | 1.098 | 1.092 | air | asphere |
| 5 | 12.765 | 1.496 | 1.96 / 17.5 | element 3 |
| 6 | -8.112 | 0.356 | air |  |
| 7 | infinity | 0.512 | air | stop |
| 8 | 14.870 | 0.974 | 1.54 / 56.0 | element 4, asphere |
| 9 | -1.854 | 0.03 | air | asphere |
| 10 | -10.771 | 0.435 | 1.67 / 19.2 | element 5, asphere |
| 11 | 1.829 | 0.152 | air | asphere |
| 12 | 1.681 | 1.806 | 1.54 / 56.0 | element 6, asphere |
| 13 | -2.218 | 0.898 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2.2512 | 4.4515E-02 | -3.037E-02 | 1.0179E-02 | -1.5695E-03 | -1.9331E-04 | 1.4343E-04 | -2.8822E-05 | 2.7186E-06 | -1.023E-07 |
| 4 | -0.84277 | 9.9051E-02 | 7.0144E-03 | -2.0033E-01 | 3.7442E-01 | -3.7297E-01 | 2.2234E-01 | -8.0755E-02 | 1.7224E-02 | -1.7485E-03 |
| 8 | 203.6 | -1.3892E-04 | -1.3635E-01 | 7.987E-01 | -3.5994E+00 | 9.9523E+00 | -1.775E+01 | 1.9404E+01 | -1.1774E+01 | 3.0244E+00 |
| 9 | 0.77543 | 1.8761E-01 | -1.2636E+00 | 4.1933E+00 | -9.4996E+00 | 1.4242E+01 | -1.3886E+01 | 8.4608E+00 | -2.9228E+00 | 4.3633E-01 |
| 10 | 77.404 | 2.8099E-03 | -8.7126E-01 | 3.2043E+00 | -7.6592E+00 | 1.187E+01 | -1.1939E+01 | 7.5654E+00 | -2.7358E+00 | 4.2925E-01 |
| 11 | -12.589 | -6.4347E-02 | 5.0131E-02 | -1.7737E-02 | -6.98E-02 | 1.4094E-01 | -1.3127E-01 | 6.9377E-02 | -1.9915E-02 | 2.4032E-03 |
| 12 | -8.2225 | -2.0115E-03 | 1.5718E-02 | -1.4014E-02 | 7.006E-03 | -2.3387E-03 | 4.9148E-04 | -5.1961E-05 | -1.3787E-06 | 1.682E-07 |
| 13 | 0.15834 | 2.7276E-02 | -8.8334E-03 | 1.2414E-02 | -9.1069E-03 | 4.7886E-03 | -1.6029E-03 | 3.2312E-04 | -3.732E-05 | 2.0127E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.0231 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.0,
  1.671 for 1.67 / 19.2 the focal length is 1.061 mm and the rays meet; with the printed ones it is
  1.077 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
