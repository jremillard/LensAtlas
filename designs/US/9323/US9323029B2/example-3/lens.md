# Miniature camera lens, 6 elements, 5.11 mm, f/2.05

- lens: US9323029B2/example-3
- source: US9323029B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2.05
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
5.11 mm at f/2.05, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16227 | air | stop |
| 2 | 2.4443 | 0.77148 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -138.24696 | 0.04087 | air | asphere |
| 4 | 6.48168 | 0.29093 | 1.6335 / 23.618 | element 2, asphere |
| 5 | 3.27204 | 0.61343 | air | asphere |
| 6 | 14.52377 | 0.4572 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 25.0345 | 0.38017 | air | asphere |
| 8 | 49.94993 | 0.41504 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -2.23032 | 0.10829 | air | asphere |
| 10 | -1.41785 | 0.47628 | 1.6335 / 23.618 | element 5, asphere |
| 11 | -1.66227 | 0.51472 | air | asphere |
| 12 | -30.80746 | 0.86227 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.91322 | 0.5193 | air | asphere |
| 14 | infinity | 0.27263 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.47063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3095166 | -1.1445914E-02 | -9.089362E-03 | 5.2031825E-02 | -1.1645246E-01 | -2.4893377E-02 | 9.237494E-01 | -2.6152176E+00 |
| 3 | 8.0720329 | -1.9460569E-01 | 1.0364465E-01 | -7.7562176E-01 | 5.0148286E+00 | -1.0624073E+01 | 9.7710629E+00 | -1.4606834E+00 |
| 4 | -22.341937 | -2.5516515E-01 | 7.0669646E-02 | 4.878583E-01 | -1.4029639E-01 | -5.0472243E-01 | 2.5577237E-01 | 9.9701954E-02 |
| 5 | -8.1610948 | -7.392548E-02 | 4.2581379E-02 | 1.0235062E-01 | -4.5127772E-02 | -1.5782182E-02 | -5.9110644E-02 | 3.1892154E-02 |
| 6 | 7.4260955 | -1.1055149E-01 | 1.1422504E-01 | 1.1352538E-01 | -1.1474924E+00 | 2.473389E+00 | -1.8225982E+00 | -1.4397291E+00 |
| 7 | -4234.3103 | -1.4144925E-01 | 2.2024398E-01 | -2.0968325E-02 | -1.0821569E+00 | 2.3986302E+00 | -2.6144015E+00 | 1.8798794E+00 |
| 8 | 99 | -1.2857377E-01 | 1.1120002E-01 | 9.0554812E-02 | -5.7136476E-01 | 6.4978122E-01 | 4.3765206E-01 | -2.0134634E+00 |
| 9 | 0.5164298 | -1.5944515E-01 | 3.678276E-01 | 6.2274659E-01 | -2.7275143E+00 | 4.163362E+00 | -3.5477703E+00 | 9.9728208E-01 |
| 10 | -4.0157435 | -1.0790011E-01 | 4.352171E-01 | -6.867591E-02 | -6.1207352E-01 | 4.9680267E-01 | -2.1054857E-01 | 1.6618335E-01 |
| 11 | -0.89990244 | 1.2252748E-01 | 6.4823974E-02 | -9.5332951E-02 | -4.1159424E-02 | 3.9387768E-02 | 1.1003405E-02 | -6.3320667E-03 |
| 12 | 9.689633 | -6.6928201E-02 | 1.7136427E-02 | 4.2304823E-03 | -6.9458108E-03 | 3.0775483E-03 | 1.368571E-04 | 2.513156E-04 |
| 13 | -6.8744527 | -5.9784711E-02 | 3.8685101E-02 | -1.1224341E-02 | 9.3787113E-04 | 2.5428008E-04 | -7.3472598E-05 | 1.3761492E-05 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | 3.5867729E+00 | -2.6761401E+00 | 1.0405588E+00 | -1.6556463E-01 |
| 3 | -5.3434187E+00 | 5.2397236E+00 | -2.1066102E+00 | 3.3017604E-01 |
| 4 | -1.8144934E-01 | 3.6572833E-01 | -3.4037982E-01 | 1.0138921E-01 |
| 5 | 6.587922E-02 | -6.4420099E-02 | 1.7819058E-02 | -9.3092877E-04 |
| 6 | 3.9238431E+00 | -3.1875403E+00 | 1.1939767E+00 | -1.7415877E-01 |
| 7 | -1.2240984E+00 | 7.5883476E-01 | -3.0900631E-01 | 5.2855753E-02 |
| 8 | 2.4335836E+00 | -1.4977289E+00 | 4.7668929E-01 | -6.2439659E-02 |
| 9 | 1.276495E+00 | -1.4661887E+00 | 5.9023505E-01 | -8.6266989E-02 |
| 10 | 4.0272055E-03 | -1.3667776E-01 | 8.1611555E-02 | -1.4440192E-02 |
| 11 | -4.1363712E-03 | 2.4326495E-03 | -3.4311049E-04 | 4.0233836E-06 |
| 12 | -3.5194227E-04 | 7.8000979E-05 | 1.8816008E-07 | -9.4473991E-07 |
| 13 | -7.4311672E-06 | 2.3897572E-06 | -3.4821243E-07 | 1.962553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
