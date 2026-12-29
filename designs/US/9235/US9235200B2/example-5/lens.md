# Miniature camera lens, 6 elements, 2.584 mm

- lens: US9235200B2/example-5
- source: US9235200B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.584
- f_number: 2.37
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.584 mm.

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
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.20515 | 0.25 | 1.63351 / 23.63 | element 1, asphere |
| 2 | 1.97194 | 0.284 | air | asphere |
| 3 | infinity | -0.018 | air | stop |
| 4 | 2.43954 | 0.465 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.53251 | 0.273 | air | asphere |
| 6 | -1.96357 | 0.25 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 51.26493 | 0.116 | air | asphere |
| 8 | -4.23525 | 0.448 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -1.97289 | 0.08 | air | asphere |
| 10 | -3.87904 | 0.562 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -0.94287 | 0.08 | air | asphere |
| 12 | 1.07983 | 0.38 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.50926 | 0.527 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.1058079 | -1.0460264E-02 | 3.7661989E-02 | 3.3941097E-01 | -9.0450695E-01 | 4.3871999E-01 | 1.5590898E+00 | -2.402964E+00 |
| 2 | -3.8852828 | 3.2368654E-02 | -7.0648048E-02 | 1.5668551E+00 | -2.0565236E+00 | -8.5577531E+00 | 3.7421034E+01 | -5.3183063E+01 |
| 4 | -10.0408152 | -2.547434E-02 | 3.4156395E-01 | -9.7986518E-01 | 2.0504349E+00 | -9.7059908E-01 | -4.5336827E+00 | 8.3616791E+00 |
| 5 | -2.8623376 | 1.1085741E-02 | -2.9341977E-01 | 2.0759878E-02 | 3.2086033E-01 | -3.3937443E-01 | -1.7588309E+00 | 4.2451708E+00 |
| 6 | -7.6497647 | -2.3364908E-02 | -9.0830733E-01 | 1.3656774E+00 | -2.6864726E+00 | 1.1135075E+00 | 9.5164298E+00 | -1.6988976E+01 |
| 7 | 48.971319 | 9.930098E-02 | -1.4562364E+00 | 3.0032312E+00 | -2.6890356E+00 | 1.1809251E+00 | -5.0022254E-01 | 5.9909498E-01 |
| 8 | 7.6721186 | 5.3270847E-02 | -5.0980471E-01 | -6.0238537E-01 | 6.0543851E+00 | -8.695456E+00 | 2.3785652E+00 | 3.2139045E+00 |
| 9 | -2.4105488 | -9.831742E-02 | -1.447909E-02 | -1.4396622E+00 | 3.611475E+00 | -1.834938E+00 | -8.0611778E-01 | -1.1407184E-01 |
| 10 | -31.898838 | -2.5518311E-02 | -1.5379737E-01 | -1.2118823E-01 | 5.4305797E-01 | -1.271176E-02 | -3.424097E-01 | -1.5108362E-01 |
| 11 | -1.1075584 | -2.0596253E-01 | 1.1076707E+00 | -1.357256E+00 | 3.1532441E-01 | 3.4722018E-01 | -1.9829287E-02 | -1.1977534E-01 |
| 12 | -3.6367476 | -1.346616E-01 | -3.0757132E-01 | -4.3076854E-02 | 4.7451052E-01 | -3.840559E-01 | 1.4893782E-01 | -3.0196171E-02 |
| 13 | -2.9416425 | 5.9162027E-03 | -5.2395045E-01 | 5.991811E-01 | -2.426036E-01 | -3.3032321E-02 | 6.601926E-02 | -2.3193192E-02 |

| surface | A10 |
|---|---|
| 1 | 8.9385938E-01 |
| 2 | 2.693199E+01 |
| 4 | -4.769147E+00 |
| 5 | -3.1457815E+00 |
| 6 | 8.1474674E+00 |
| 7 | -4.6380248E-01 |
| 8 | -1.8833616E+00 |
| 9 | 6.177725E-01 |
| 10 | 1.9886031E-01 |
| 11 | 2.811056E-02 |
| 12 | 2.4156962E-03 |
| 13 | 2.8679642E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.584 | mm | 0.0103 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.128 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
