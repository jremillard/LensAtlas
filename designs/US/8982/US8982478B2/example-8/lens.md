# Miniature camera lens, 5 elements, 4.07 mm

- lens: US8982478B2/example-8
- source: US8982478B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.6808 | 0.69 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -23.9719 | 0.166 | air | asphere |
| 4 | -2.7566 | 0.304 | 1.63351 / 23.63 | element 2, asphere |
| 5 | -18.9949 | 0.281 | air | asphere |
| 6 | 6.76 | 0.348 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -37.9996 | 0.498 | air | asphere |
| 8 | -2.7367 | 0.33 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -8.1929 | 0.122 | air | asphere |
| 10 | 1.081 | 0.504 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.1623 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -23.8823 | -8.01029E-03 | 7.57935E-01 | -7.90998E-01 | 1.42293E+00 | -1.58208E+01 | 6.17285E+01 | -1.18007E+02 |
| 3 | -635.999 | -1.10075E-02 | 9.73856E-04 | 3.29062E-01 | -1.94354E+00 | 4.09745E+00 | -3.47166E+00 | 1.37904E+00 |
| 4 | -48.1536 | -2.9063E-02 | -7.37298E-02 | -1.16428E-01 | 1.87178E+00 | -7.48925E+00 | 1.43798E+01 | -1.05027E+01 |
| 5 | -6953.35 | 5.24943E-02 | -2.0843E-01 | 5.95955E-01 | -8.71975E-01 | 5.46055E-01 | 5.23808E-01 | -1.03741E+00 |
| 6 | -108.423 | -1.20776E-01 | 9.05217E-01 | -2.64133E+00 | 3.75149E+00 | -3.2593E+00 | 1.53869E+00 | -1.49028E+00 |
| 7 | -8.31852 | 4.56293E-02 | -1.28292E-01 | 8.27454E-01 | -1.99453E+00 | 1.08497E+00 | 6.8082E-01 | 6.06619E-01 |
| 8 | -79.3655 | -1.58174E-01 | 7.08341E-01 | -1.07014E+00 | 1.18865E+00 | -6.93158E-01 | -8.99894E-01 | 8.95643E-01 |
| 9 | -22.2973 | -5.93602E-02 | -4.49042E-01 | 1.66858E+00 | 2.20211E-01 | -7.70013E+00 | 1.44665E+01 | -1.40307E+01 |
| 10 | -34.1667 | 5.89656E-01 | -7.85678E-01 | -1.53695E-01 | 8.77863E-01 | -5.54372E-01 | -1.93578E-01 | 3.50532E-01 |
| 11 | -4.45144 | 2.52201E-01 | -1.39328E+00 | 3.47571E+00 | -5.43169E+00 | 5.00596E+00 | -2.42304E+00 | 3.07293E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19231E+02 | -5.34045E+01 | 2.61311E+00 | -1.27117E+01 | 3.07617E+01 | -1.98955E+01 | 4.27014E+00 |
| 3 | -5.38352E+00 | 1.11153E+01 | -6.52067E+00 | -2.18017E+00 | 2.82339E+00 | 2.61814E-01 | -5.78042E-01 |
| 4 | -3.04661E+00 | -6.52249E-01 | 2.31183E+01 | -2.77483E+01 | 9.74433E+00 | 1.96542E+00 | -1.47749E+00 |
| 5 | 7.40814E-01 | -1.86751E+00 | 3.06012E+00 | -1.61821E+00 | -2.95685E-01 | 6.86014E-01 | -2.85455E-01 |
| 6 | 4.97605E+00 | -5.92196E+00 | -8.30138E-02 | 4.81352E+00 | -3.49529E+00 | 1.12761E+00 | -2.07267E-01 |
| 7 | -2.48492E+00 | 1.00019E+00 | 7.4998E-01 | -4.23488E-01 | 7.44654E-02 | -1.94754E-01 | 1.07574E-01 |
| 8 | 1.01138E+00 | -1.16583E+00 | -3.36032E-01 | 6.9303E-01 | -1.66741E-01 | -4.64114E-02 | 1.8186E-02 |
| 9 | 9.87599E+00 | -8.98562E+00 | 1.06707E+01 | -9.53725E+00 | 5.18912E+00 | -1.53797E+00 | 1.90732E-01 |
| 10 | -1.14059E-01 | 1.96828E-02 | -2.05453E-02 | 6.18022E-03 | 2.35005E-03 | -1.17047E-03 | 1.08486E-04 |
| 11 | 1.4317E-01 | 8.79521E-02 | -1.39559E-01 | 5.22151E-02 | -4.83527E-03 | -1.24939E-03 | 2.34473E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.44 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `bf` (calculated 1.44611): paraxial focus of the printed rounded data is 1.446
  against printed Bf 1.44.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
