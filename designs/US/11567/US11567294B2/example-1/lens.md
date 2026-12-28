# Camera lens, 7 elements, 20 mm, f/1.22

- lens: US11567294B2/example-1
- source: US11567294B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 1.22
- half_field_deg: 20.5
- wavelength_um: 0.75
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 20 mm at f/1.22, with a half field of 20.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.75 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7604 | 2.795 | 1.70504 / 53.34 | element 1, asphere |
| 2 | 34.4818 | 0.2775 | air | asphere |
| 3 | 11.6975 | 4.4114 | 1.8583 / 40.15 | element 2 |
| 4 | -87.886 | 0.8657 | 1.72594 / 27.23 | element 3 |
| 5 | 7.5646 | 2.0219 | air |  |
| 6 | infinity | 0.7249 | air | stop |
| 7 | 41.7257 | 3.9336 | 1.7211 / 54.07 | element 4 |
| 8 | -7.3344 | 0.7858 | 1.78771 / 24.87 | element 5 |
| 9 | -141.9597 | 0.2361 | air |  |
| 10 | 48.8223 | 4.1994 | 1.90008 / 23.41 | element 6 |
| 11 | -24.527 | 1.9573 | air |  |
| 12 | -12.1696 | 0.9415 | 1.57718 / 58.85 | element 7, asphere |
| 13 | infinity | 0.8342 | air | asphere |
| 14 | infinity | 4.3473 | 1.48317 / 69.78 |  |
| 15 | infinity | 0.004314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.51934053633E-20 | 2.19863539151E-04 | -8.33260192383E-05 | -3.36676385745E-06 | 5.28389946499E-06 | -1.25074420634E-07 | -1.80409797357E-07 |
| 2 | 0 | -1.05482521138E-19 | 2.98916652443E-04 | -9.51437130139E-05 | -1.09025196656E-05 | 7.83435823064E-06 | 2.19445490256E-07 | -3.48821830423E-07 |
| 12 | 0 | 4.33059336642E-19 | 7.79656713505E-04 | 8.97783471078E-05 | -3.94785905188E-04 | 4.9381973366E-06 | 6.56526981672E-05 | 8.28319786511E-07 |
| 13 | 0 | -6.87041636081E-19 | 9.07722002214E-04 | -1.81130627586E-04 | -3.12625213881E-04 | 5.9146547693E-05 | 4.22203140561E-05 | -7.83915779074E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.88861244029E-09 | 3.79011591796E-09 | -9.08231546668E-11 | -4.95835937429E-11 | 5.48357698148E-13 | 3.74863244715E-13 | -7.01738270059E-16 |
| 2 | 5.68702096588E-10 | 8.98748600647E-09 | -1.01445402504E-10 | -1.33998905344E-10 | 1.56244278887E-12 | 1.07437161642E-12 | -7.79215078621E-15 |
| 12 | -6.7357561306E-06 | -2.0835841124E-07 | 4.18277281986E-07 | 1.62815275357E-08 | -1.51819936205E-08 | -6.25859705443E-10 | 2.9348723485E-10 |
| 13 | -3.26322501398E-06 | 5.34267757863E-07 | 1.53170228605E-07 | -2.10057773982E-08 | -4.28425968645E-09 | 4.7913622351E-10 | 6.51906853256E-11 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | -1.26312681624E-15 | 0 | 0 |
| 2 | -3.58889746686E-15 | 0 | 0 |
| 12 | 1.21290804345E-11 | -2.31332659313E-12 | -9.51578137229E-14 |
| 13 | -5.88015694238E-12 | -4.12217161943E-13 | 2.99593826546E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `bf` (calculated 4.36655): printed Bf is correct from the last (plano,
  aspheric) surface of the last lens; the calculation started one surface earlier and counted that
  lens as a plate.
