# Miniature camera lens, 8 elements, 8.358 mm, f/2.4

- lens: US12019213B2/embodiment-1
- source: US12019213B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.358
- f_number: 2.4
- half_field_deg: 21.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 8.358 mm at f/2.4, with a half field of
21.13 degrees.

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
- Half field: 21.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.521 | air | stop in the patent, stop |
| 2 | 2.935 | 1.067 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -9.684 | 0.078 | air | 2 in the patent, asphere |
| 4 | 111.703 | 0.314 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -41.247 | 0.077 | air | 4 in the patent, asphere |
| 6 | -13.239 | 0.454 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -15.04 | 0.101 | air | 6 in the patent, asphere |
| 8 | -4.094 | 0.299 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 8.606 | 0.105 | air | 8 in the patent, asphere |
| 10 | 2.286 | 0.822 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 2.107 | 1.432 | air | 10 in the patent, asphere |
| 12 | -14.217 | 0.619 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -6.116 | 0.293 | air | 12 in the patent, asphere |
| 14 | -5.999 | 0.792 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -4.367 | 0.384 | air | 14 in the patent, asphere |
| 16 | 4.985 | 0.486 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 2.624 | 0.728 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.49 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27183 | -4.5376E-04 | 3.8781E-05 | -3.3847E-04 | 4.9797E-04 | -4.6417E-04 | 2.6544E-04 | -8.8115E-05 |
| 3 | -53.769 | 1.2398E-02 | -2.4648E-02 | 3.3605E-02 | -2.965E-02 | 1.8245E-02 | -7.6449E-03 | 2.0577E-03 |
| 4 | 99 | 2.1508E-02 | -4.1067E-02 | 4.7224E-02 | -4.1554E-02 | 2.8331E-02 | -1.4018E-02 | 4.5139E-03 |
| 5 | 99 | 2.4366E-02 | -4.7851E-02 | 4.3246E-02 | -2.6016E-02 | 1.4237E-02 | -7.6492E-03 | 2.9789E-03 |
| 6 | -99 | 5.8674E-03 | -3.0661E-02 | 3.8205E-02 | -2.0092E-02 | 3.2394E-03 | 2.3618E-03 | -1.7014E-03 |
| 7 | 54.421 | -3.8537E-02 | 1.5452E-02 | 1.244E-02 | -2.1742E-02 | 1.4921E-02 | -3.971E-03 | -7.7436E-04 |
| 8 | -14.695 | 5.7048E-02 | -2.9906E-02 | -6.5606E-03 | 3.3047E-02 | -3.5876E-02 | 2.4223E-02 | -1.0871E-02 |
| 9 | 30.729 | 1.5527E-02 | 1.3419E-01 | -3.115E-01 | 4.5486E-01 | -4.5536E-01 | 3.1214E-01 | -1.3949E-01 |
| 10 | -12.763 | 1.4898E-02 | 5.3213E-02 | -1.3563E-01 | 2.0986E-01 | -2.1331E-01 | 1.4467E-01 | -6.2899E-02 |
| 11 | -7.0592 | 6.9292E-02 | -4.8822E-02 | 5.2366E-02 | -5.7911E-02 | 5.5131E-02 | -3.8247E-02 | 1.7451E-02 |
| 12 | 49.123 | 7.6081E-03 | -1.9327E-02 | 2.356E-02 | -1.9984E-02 | 1.1344E-02 | -4.2406E-03 | 1.0031E-03 |
| 13 | 2.0237 | 5.8919E-02 | -8.314E-02 | 7.0983E-02 | -4.1979E-02 | 1.6857E-02 | -4.4865E-03 | 7.5472E-04 |
| 14 | -65.011 | 4.4349E-02 | -7.243E-02 | 5.2057E-02 | -2.5637E-02 | 8.4299E-03 | -1.817E-03 | 2.4531E-04 |
| 15 | 0.090463 | 5.1612E-02 | -5.1315E-02 | 2.9307E-02 | -1.1797E-02 | 3.2846E-03 | -6.2164E-04 | 7.6471E-05 |
| 16 | -15.153 | -3.4894E-02 | 1.8792E-03 | 2.6657E-03 | -1.0728E-03 | 2.2069E-04 | -2.7144E-05 | 1.9933E-06 |
| 17 | -10.558 | -2.8745E-02 | 5.3292E-03 | -9.4257E-04 | 2.0051E-04 | -4.096E-05 | 5.8785E-06 | -4.9944E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.592E-05 | -1.1855E-06 |
| 3 | -3.162E-04 | 2.0848E-05 |
| 4 | -8.231E-04 | 6.3621E-05 |
| 5 | -6.4387E-04 | 5.6717E-05 |
| 6 | 4.6215E-04 | -4.8102E-05 |
| 7 | 6.8152E-04 | -1.0879E-04 |
| 8 | 2.8846E-03 | -3.3234E-04 |
| 9 | 3.6424E-02 | -4.1958E-03 |
| 10 | 1.5824E-02 | -1.7465E-03 |
| 11 | -4.6365E-03 | 5.4292E-04 |
| 12 | -1.3596E-04 | 8.038E-06 |
| 13 | -7.2462E-05 | 3.0133E-06 |
| 14 | -1.8875E-05 | 6.4493E-07 |
| 15 | -5.5286E-06 | 1.7875E-07 |
| 16 | -8.058E-08 | 1.3768E-09 |
| 17 | 2.2371E-08 | -4.1159E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.358 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.13 deg | 3.282 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
