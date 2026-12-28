# Wide-angle lens, 4 elements, 1.89 mm, f/2.42

- lens: US12710621B2/embodiment-1
- source: US12710621B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.89
- f_number: 2.42
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.89 mm at f/2.42, with a half field of 46.5 degrees.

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
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.109 | air | stop |
| 2 | 0.7498 | 0.278 | 1.487 / 70.4 | element 1, asphere |
| 3 | 2.0585 | 0.069 | air | asphere |
| 4 | infinity | 0.101 | air |  |
| 5 | -4.0551 | 0.143 | 1.669 / 19.5 | element 2, asphere |
| 6 | -10.4213 | 0.114 | air | asphere |
| 7 | -1.9481 | 0.284 | 1.544 / 56 | element 3, asphere |
| 8 | -0.7852 | 0.166 | air | asphere |
| 9 | infinity | 0.476 | air |  |
| 10 | -19.2308 | 0.23 | 1.535 / 55.9 | element 4, asphere |
| 11 | 0.9902 | 0.391 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0507711 | -3.09811633E-01 | 1.84597592E+01 | -4.62812007E+02 | 6.68611716E+03 | -5.59756452E+04 | 2.62937657E+05 | -6.12120398E+05 |
| 3 | 4.64007 | -3.1342885E-01 | 1.28602185E+01 | -4.21762388E+02 | 7.65617287E+03 | -8.47147327E+04 | 5.52374627E+05 | -1.93898029E+06 |
| 5 | -4.08809 | -1.73314486E+00 | 4.94753513E+01 | -2.36307604E+03 | 6.39730666E+04 | -1.07773081E+06 | 1.15838276E+07 | -7.93068688E+07 |
| 6 | 99 | -2.54271624E-01 | -3.13074972E+01 | 1.16318381E+03 | -2.60497221E+04 | 3.71881071E+05 | -3.4864301E+06 | 2.16960237E+07 |
| 7 | 2.72695 | 1.62419396E-01 | -1.68958244E+01 | 4.35961979E+02 | -6.35015756E+03 | 5.91759739E+04 | -3.61694701E+05 | 1.46930348E+06 |
| 8 | -0.913754 | -2.70237641E-01 | 3.65467823E+00 | -4.75109442E+01 | 6.04838054E+02 | -5.54173029E+03 | 3.51233219E+04 | -1.49207143E+05 |
| 10 | 93.1327 | -1.49915918E+00 | 1.55298127E+00 | 3.73212659E+00 | -2.14459183E+01 | 5.20185609E+01 | -7.60974072E+01 | 7.25928961E+01 |
| 11 | -0.841155 | -1.63154911E+00 | 3.92795277E+00 | -8.88212416E+00 | 1.56819417E+01 | -1.98491884E+01 | 1.66191743E+01 | -7.98313527E+00 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 4.82916459E+05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.80210402E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 3.34052836E+08 | -7.87024156E+08 | 7.91260567E+08 | 0 | 0 | 0 |
| 6 | -8.85686927E+07 | 2.27486272E+08 | -3.32688716E+08 | 2.10749657E+08 | 0 | 0 |
| 7 | -3.93392208E+06 | 6.66449151E+06 | -6.46377859E+06 | 2.72915389E+06 | 0 | 0 |
| 8 | 4.30595451E+05 | -8.5677452E+05 | 1.16728652E+06 | -1.04402524E+06 | 5.52288828E+05 | -1.30641061E+05 |
| 10 | -4.63417845E+01 | 1.96850318E+01 | -5.34615076E+00 | 8.40391472E-01 | -5.81754695E-02 | 0 |
| 11 | 8.79150694E-01 | 1.42547478E+00 | -9.77647243E-01 | 2.99660018E-01 | -4.68392889E-02 | 3.02152517E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.01 | mm | 0.0801 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
