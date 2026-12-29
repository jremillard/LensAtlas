# Miniature camera lens, 5 elements, 4.23 mm

- lens: US9547156B2/example-2
- source: US9547156B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.4
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.23 mm.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.4958 | 0.68 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 64.7202 | 0.05 | air | asphere |
| 4 | -41.6732 | 0.28 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.785 | 0.47 | air | asphere |
| 6 | -36.6051 | 0.28 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 18.5116 | 0.33 | air | asphere |
| 8 | -2.8966 | 0.7 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.8705 | 0.27 | air | asphere |
| 10 | -5.7915 | 0.31 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3975 | 0.56 | air | asphere |
| 12 | infinity | 0.31 | 1.567 / 37.8 |  |
| 13 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17584215 | -6.658775E-02 | 6.9805712E-01 | -4.9062147E+00 | 3.3754541E+01 | -1.9351566E+02 | 8.2142807E+02 | -2.5139142E+03 |
| 3 | -2044.5254 | -1.3575411E-01 | 6.3149232E-01 | -1.1305214E+00 | -1.1793706E+00 | 7.9241076E+00 | -9.0729104E+00 | -4.1397576E+00 |
| 4 | -2859.4418 | -4.7437356E-02 | 8.1975024E-02 | -2.1873602E-01 | 8.6590541E+00 | -7.7257895E+01 | 3.6874691E+02 | -1.1488107E+03 |
| 5 | -0.8284906 | 4.6050563E-02 | -4.4791677E-01 | 2.0448757E+00 | -4.1745229E+00 | 1.7812023E+00 | 8.2837771E+00 | -1.3695138E+01 |
| 6 | -11559969 | -9.4395175E-02 | 6.0770851E-01 | -3.5520635E+00 | 6.6618693E+00 | -2.6968941E+00 | -1.1828284E+01 | 1.9246867E+01 |
| 7 | 20.674514 | 1.2684281E-02 | -5.2714835E-01 | 3.5565261E+00 | -2.3089208E+01 | 1.0249675E+02 | -3.2829384E+02 | 7.7189778E+02 |
| 8 | -0.49534345 | -6.7070893E-02 | 1.3355929E-01 | 5.5844406E-01 | -6.2407365E+00 | 2.7326728E+01 | -7.7707243E+01 | 1.592596E+02 |
| 9 | -1.2268419 | 1.2844182E-02 | 2.8773131E-01 | -7.1362728E-01 | 3.9349368E+00 | -1.5808569E+01 | 4.0201099E+01 | -7.1161412E+01 |
| 10 | -3.0884986 | -1.0173925E-01 | 4.044747E-01 | -1.1395756E+00 | 2.9815345E+00 | -6.7856163E+00 | 1.1977516E+01 | -1.569434E+01 |
| 11 | -1.0074299637 | 1.1540164E-02 | -8.6436315E-01 | 1.5072929E+00 | -1.9510411E+00 | 2.8087921E+00 | -4.1551091E+00 | 4.9292858E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019838E+03 | -9.1746714E+03 | 1.0988746E+04 | -9.3795039E+03 | 5.3948381E+03 | -1.8678196E+03 | 2.9296304E+02 |
| 3 | 1.1137397E+01 | -1.6061102E+00 | 1.0426444E+01 | -4.0362226E+01 | 4.3994066E+01 | -1.928717E+01 | 2.7364952E+00 |
| 4 | 2.5367426E+03 | -4.1061193E+03 | 4.8733705E+03 | -4.1258333E+03 | 2.3500247E+03 | -8.0310035E+02 | 1.2380336E+02 |
| 5 | 4.4124799E+00 | 1.623711E-02 | 1.1384795E+01 | -1.2278251E+01 | -3.7074961E+00 | 1.0247038E+01 | -3.8623531E+00 |
| 6 | -4.6215347E+00 | -7.5446809E+00 | -6.9890013E+00 | 2.2453421E+01 | -1.5606031E+01 | 3.5790074E+00 | 4.3652736E-02 |
| 7 | -1.3383413E+03 | 1.7046286E+03 | -1.5721425E+03 | 1.0193768E+03 | -4.3976577E+02 | 1.13146E+02 | -1.3118643E+01 |
| 8 | -2.4088775E+02 | 2.6873181E+02 | -2.1866726E+02 | 1.2681447E+02 | -4.9961171E+01 | 1.2028895E+01 | -1.3350707E+00 |
| 9 | 9.2219063E+01 | -8.8379884E+01 | 6.1746727E+01 | -3.0420586E+01 | 9.9672604E+00 | -1.942629E+00 | 1.7002275E-01 |
| 10 | 1.4992099E+01 | -1.0320218E+01 | 5.0434979E+00 | -1.7026118E+00 | 3.7684226E-01 | -4.9146617E-02 | 2.8608039E-03 |
| 11 | -4.2717232E+00 | 2.6559589E+00 | -1.1739901E+00 | 3.609117E-01 | -7.3489825E-02 | 8.9171088E-03 | -4.8734495E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.45 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
