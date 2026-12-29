# Miniature camera lens, 5 elements, 3.53 mm

- lens: US9547156B2/example-3
- source: US9547156B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.55
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.53 mm.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.4092 | 0.66 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 7.0909 | 0.05 | air | asphere |
| 4 | -38.9984 | 0.28 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 8.5932 | 0.47 | air | asphere |
| 6 | -43.2321 | 0.3 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 14.3556 | 0.26 | air | asphere |
| 8 | -3.1327 | 0.7 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.8657 | 0.34 | air | asphere |
| 10 | -6.3828 | 0.31 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.2051 | 0.56 | air | asphere |
| 12 | infinity | 0.31 | 1.567 / 37.8 |  |
| 13 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.23291706 | -4.5297707E-02 | 5.930536E-01 | -4.6724684E+00 | 3.3724346E+01 | -1.9391161E+02 | 8.2137447E+02 | -2.5133305E+03 |
| 3 | -805.41805 | -5.3875933E-02 | 4.7507243E-01 | -1.3445347E+00 | -1.1045262E+00 | 7.7931485E+00 | -9.2001517E+00 | -3.3555084E+00 |
| 4 | -140.69518 | -4.6006564E-03 | -1.7884366E-01 | -1.3313958E-01 | 8.622887E+00 | -7.7283859E+01 | 3.6888036E+02 | -1.1481567E+03 |
| 5 | 16.67844 | 4.2324922E-02 | -4.0459104E-01 | 2.0586417E+00 | -4.1839327E+00 | 1.6289163E+00 | 8.8568053E+00 | -1.2822497E+01 |
| 6 | -8537681.8 | -8.5854094E-02 | 4.8562623E-01 | -3.0844302E+00 | 6.0226739E+00 | -2.3918231E+00 | -1.1744966E+01 | 1.9298442E+01 |
| 7 | 9.174525 | 2.4956231E-02 | -5.1816986E-01 | 3.5388749E+00 | -2.3028204E+01 | 1.0251293E+02 | -3.2829943E+02 | 7.7184737E+02 |
| 8 | -0.51969588 | -3.9613274E-02 | 9.0684975E-02 | 5.7781689E-01 | -6.2589889E+00 | 2.7316079E+01 | -7.7703089E+01 | 1.5926686E+02 |
| 9 | -1.23433538 | -7.9521974E-03 | 3.3238711E-01 | -8.4761263E-01 | 3.9967369E+00 | -1.5823263E+01 | 4.0195073E+01 | -7.1161659E+01 |
| 10 | -2.1229552 | -7.0579936E-02 | 3.4713904E-01 | -1.1503475E+00 | 2.9760918E+00 | -6.78662E+00 | 1.1977711E+01 | -1.5694431E+01 |
| 11 | -1.014069733 | 3.5910537E-02 | -8.99557E-01 | 1.5109128E+00 | -1.9467024E+00 | 2.8093373E+00 | -4.1562461E+00 | 4.92943E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019934E+03 | -9.1744616E+03 | 1.0988397E+04 | -9.3802073E+03 | 5.3951511E+03 | -1.8687739E+03 | 2.9436909E+02 |
| 3 | 1.1839021E+01 | -1.0908568E+00 | 9.231051E+00 | -4.1313384E+01 | 4.5196322E+01 | -1.9561531E+01 | 6.216884E-01 |
| 4 | 2.5365506E+03 | -4.1056076E+03 | 4.8738345E+03 | -4.1273067E+03 | 2.3498393E+03 | -8.0151522E+02 | 1.208087E+02 |
| 5 | 3.5736488E+00 | -1.4574203E+00 | 8.243992E+00 | -6.5244491E+00 | -7.7218028E-01 | 8.7602563E+00 | -7.4566846E+00 |
| 6 | -4.7843033E+00 | -7.4449975E+00 | -7.2803649E+00 | 2.2378059E+01 | -1.5455952E+01 | 3.5649682E+00 | 2.4190658E-01 |
| 7 | -1.3383447E+03 | 1.704637E+03 | -1.5721463E+03 | 1.0193813E+03 | -4.3976475E+02 | 1.13142E+02 | -1.3126075E+01 |
| 8 | -2.4088817E+02 | 2.6873382E+02 | -2.1866553E+02 | 1.2681513E+02 | -4.9961119E+01 | 1.2028482E+01 | -1.3353758E+00 |
| 9 | 9.2207085E+01 | -8.8387119E+01 | 6.1756077E+01 | -3.0419153E+01 | 9.9649118E+00 | -1.9378202E+00 | 1.6842977E-01 |
| 10 | 1.4992375E+01 | -1.0320166E+01 | 5.0439708E+00 | -1.7025135E+00 | 3.7683646E-01 | -4.9161092E-02 | 2.8366378E-03 |
| 11 | -4.2718051E+00 | 2.6559319E+00 | -1.1739699E+00 | 3.6092409E-01 | -7.3490102E-02 | 8.9165533E-03 | -4.8780267E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.93 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
