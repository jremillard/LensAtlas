# Camera lens, 5 elements, 18.56 mm

- lens: US12032137B2/table-11
- source: US12032137B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.56
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 18.56 mm, with a half field of 13.25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.738 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 13.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8780 | 1.85 | 1.54 / 56.1 | element 1, asphere |
| 2 | -9.9218 | 0.2326 | air | asphere |
| 3 | -8.1330 | 0.8318 | 1.62 / 25.9 | element 2, asphere |
| 4 | 6.4950 | 0.9106 | air | asphere |
| 5 | 6.3969 | 1.03 | 1.68 / 19.2 | element 3, asphere |
| 6 | 32276.6923 | 0.04 | air | asphere |
| 7 | 22.1325 | 1.12 | 1.62 / 25.9 | element 4, asphere |
| 8 | 4.9694 | 2.6077 | air | asphere |
| 9 | 7.2348 | 1.4 | 1.54 / 56.1 | element 5, asphere |
| 10 | 7.8046 | 7.3054 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.2006 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6998 | 6.911E-04 | 7.6124E-06 | 2.8876E-06 | -5.126E-06 | 1.6496E-06 | -2.8878E-07 | 2.6193E-08 | -1.1347E-09 | 1.828E-11 |
| 2 | -9.0931 | 2.9203E-03 | -2.0154E-04 | -9.1318E-05 | 7.4141E-05 | -2.7765E-05 | 5.304E-06 | -5.4109E-07 | 2.8244E-08 | -5.9362E-10 |
| 3 | -22.1313 | -5.0394E-03 | 1.7772E-03 | -1.3894E-04 | -1.8143E-05 | -3.115E-06 | 2.3015E-06 | -3.5155E-07 | 2.2352E-08 | -5.2368E-10 |
| 4 | -1.9316 | -9.1556E-03 | 9.495E-04 | 1.1025E-03 | -6.4408E-04 | 2.2215E-04 | -5.7007E-05 | 9.9326E-06 | -1.0015E-06 | 4.3149E-08 |
| 5 | -6.6794 | 7.4071E-04 | -3.413E-03 | 1.5151E-03 | -4.2298E-04 | 1.4506E-04 | -6.0992E-05 | 1.5931E-05 | -2.1105E-06 | 1.1043E-07 |
| 6 | 5.6702 | 7.4108E-03 | -2.1254E-02 | 1.5771E-02 | -5.5133E-03 | 7.0482E-04 | 1.1047E-04 | -5.0394E-05 | 6.4895E-06 | -2.9757E-07 |
| 7 | 58.6189 | -8.1417E-04 | -1.7069E-02 | 1.5708E-02 | -5.8199E-03 | 7.1505E-04 | 1.605E-04 | -6.7861E-05 | 8.9115E-06 | -4.2246E-07 |
| 8 | 1.1419 | -9.349E-03 | 4.2649E-03 | -6.332E-04 | -1.4359E-05 | 4.6114E-05 | -1.3987E-05 | 2.4892E-06 | -3.0609E-07 | 1.9472E-08 |
| 9 | -3.8374 | -6.8737E-03 | 6.7877E-04 | -8.0045E-05 | 5.2168E-05 | -1.9357E-05 | 4.0276E-06 | -4.3924E-07 | 1.9707E-08 | -3.4246E-11 |
| 10 | -57.5173 | 7.323E-03 | -5.7929E-03 | 2.7688E-03 | -1.0268E-03 | 2.8326E-04 | -5.4415E-05 | 6.7887E-06 | -4.9048E-07 | 1.5498E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.56 | mm | 0.755 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.619 for 1.62 / 25.9 the focal length is 18.59 mm and the rays meet; with the printed ones it is
  19.27 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
