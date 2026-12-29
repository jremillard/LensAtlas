# Miniature camera lens, 6 elements, 2.11 mm

- lens: US9423594B2/example-4
- source: US9423594B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.8
- half_field_deg: 56.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 10 aspheric surfaces. The focal length is
2.11 mm.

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
- Half field: 56.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0554 | 1.24 | 1.53385 / 53.84 | element 1 |
| 2 | -4.5277 | 0.07 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 1.9864 | 0.75 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.9893 | 0.07 | air | asphere |
| 6 | -2.2813 | 0.26 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 5.2979 | 0.54 | air | asphere |
| 8 | -0.5389 | 0.42 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.7695 | 0.07 | air | asphere |
| 10 | 3.7736 | 0.45 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -1.4927 | 0.07 | air | asphere |
| 12 | 2.7467 | 0.26 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.0183 | 0.44 | air | asphere |
| 14 | infinity | 0.14 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -25.088037 | -4.500402E-02 | 6.0598121E-01 | -1.350098E+00 | 1.4513285E+00 | -7.3158146E-01 | -3.0900591E+00 | 8.2362362E+00 |
| 5 | -0.33374128 | 1.3937687E-01 | -1.597659E-01 | 2.9217488E-01 | -8.4693807E-01 | -4.9072634E-01 | 5.8086749E-01 | -1.3206638E+00 |
| 6 | -7.4078922 | 1.6542853E-01 | -3.4733935E-01 | 2.2127153E-01 | -1.0619809E+00 | -5.1318314E-01 | 1.5771057E+00 | -1.8614257E-01 |
| 7 | -0.53926489 | 6.2321388E-02 | -2.3048274E-01 | 1.1502913E+00 | -3.3033575E+00 | 3.698283E+00 | -1.3015896E+00 | -1.5818808E-01 |
| 8 | -0.84723564 | -1.7276107E-01 | 2.3521278E+00 | -8.2088291E+00 | 1.6999239E+01 | -1.7918282E+01 | 6.7452369E+00 | 3.179395E+00 |
| 9 | -1.72160922 | -4.1783501E-01 | 1.5473441E+00 | -4.6689916E+00 | 6.6279181E+00 | -4.1661269E+00 | -3.8733222E-01 | 1.8259319E+00 |
| 10 | -2 | -9.8857875E-02 | -4.1596538E-02 | -2.0895302E-02 | -5.0304167E-03 | -1.7492526E-03 | -1.2115496E-03 | -1.5851897E-03 |
| 11 | -0.36673294 | 1.1621445E-01 | 2.9140898E-02 | -6.2365182E-03 | -2.9629984E-03 | -9.3863951E-04 | 1.9417265E-04 | 5.8842055E-04 |
| 12 | -0.53102454 | 1.2020272E-01 | -1.0903338E+00 | 1.2451199E+00 | -4.6524554E-01 | -1.7516765E-01 | 2.2918601E-01 | -7.8010402E-02 |
| 13 | -10.2945937 | 1.675634E-01 | -5.1213329E-01 | 3.1980335E-01 | 1.0391551E-01 | -2.5801455E-01 | 1.4748335E-01 | -3.8874991E-02 |

| surface | A10 |
|---|---|
| 4 | -9.0238581E+00 |
| 5 | 4.6313077E+00 |
| 6 | 2.161849E+00 |
| 7 | 1.7511632E-01 |
| 8 | -2.6594324E+00 |
| 9 | -5.9416076E-01 |
| 10 | -2.7652043E-03 |
| 11 | 9.5559746E-04 |
| 12 | 8.9912905E-03 |
| 13 | 4.3306865E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.82 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
