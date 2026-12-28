# Miniature camera lens, 10 elements, 7.87 mm, f/1.85

- lens: US11774721B2/embodiment-4
- source: US11774721B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.87
- f_number: 1.85
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing unit and electronic device". It has 10 elements and 20 aspheric surfaces.
The focal length is 7.87 mm at f/1.85, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.81 | air | stop |
| 2 | 3.2217 | 0.975 | 1.544 / 56 | element 1, asphere |
| 3 | 15.088 | 0.046 | air | asphere |
| 4 | 10.5846 | 0.283 | 1.66 / 20.4 | element 2, asphere |
| 5 | 6.5349 | 0.477 | air | asphere |
| 6 | infinity | 0.196 | air |  |
| 7 | -211.8644 | 0.28 | 1.686 / 18.4 | element 3, asphere |
| 8 | 123.5031 | 0.024 | air | asphere |
| 9 | infinity | 0.006 | air |  |
| 10 | 37.2871 | 0.415 | 1.544 / 56 | element 4, asphere |
| 11 | -20.3119 | 0.068 | air | asphere |
| 12 | -16.7106 | 0.25 | 1.582 / 30.2 | element 5, asphere |
| 13 | 16.5036 | 0.17 | air | asphere |
| 14 | 16.7255 | 0.693 | 1.544 / 56 | element 6, asphere |
| 15 | -23.3372 | 0.39 | air | asphere |
| 16 | -154.6706 | 0.454 | 1.679 / 18.4 | element 7, asphere |
| 17 | -302.1148 | 0.626 | air | asphere |
| 18 | 7.5742 | 0.688 | 1.544 / 56 | element 8, asphere |
| 19 | 8.4949 | 0.407 | air | asphere |
| 20 | 3.8931 | 0.741 | 1.544 / 56 | element 9, asphere |
| 21 | 5.1261 | 0.806 | air | asphere |
| 22 | -11.3565 | 0.72 | 1.534 / 56 | element 10, asphere |
| 23 | 5.9396 | 0.5 | air | asphere |
| 24 | infinity | 0.21 | 1.517 / 64.2 |  |
| 25 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.514964 | 2.4346958E-03 | -2.7780792E-05 | 4.1561122E-04 | -2.1437276E-04 | 5.2997892E-05 | -5.129523E-06 | 0 |
| 3 | -22.5689 | 5.1735892E-03 | -4.0183559E-03 | 2.0334805E-03 | -4.8461778E-04 | 5.9294003E-05 | -3.6658949E-06 | 0 |
| 4 | 7.92274 | 5.3538682E-03 | -5.2494994E-03 | 2.5480238E-03 | -4.6761249E-04 | 3.009534E-05 | 1.6143316E-06 | 0 |
| 5 | 5.10911 | 1.2771279E-03 | -3.0374018E-03 | 1.4594918E-03 | -3.0373646E-04 | 3.2564619E-05 | 3.2204092E-07 | 0 |
| 7 | 32.5434 | -1.2545837E-02 | -7.5311457E-03 | 4.5368564E-03 | -1.2101361E-03 | 2.0001307E-04 | -1.5989806E-05 | 0 |
| 8 | 50 | -1.1763142E-03 | -2.3758239E-02 | 1.5745058E-02 | -4.8437649E-03 | 7.1268983E-04 | -2.1766339E-05 | -3.0958951E-06 |
| 10 | -72.5649 | 1.2167469E-02 | -2.2532738E-02 | 1.5661393E-02 | -5.6586685E-03 | 9.7043486E-04 | -5.1514159E-05 | -1.913205E-06 |
| 11 | 50.324 | -1.2263944E-04 | 1.2575816E-03 | -1.0429583E-03 | -1.9452354E-04 | 2.5501148E-04 | -5.3956628E-05 | 3.3607902E-06 |
| 12 | 9.98665 | 3.0125812E-03 | 1.7036654E-03 | -4.2571925E-03 | 1.9355175E-03 | -3.3123438E-04 | 1.7339187E-05 | 3.4070225E-07 |
| 13 | 0 | -1.2918652E-03 | 3.3228221E-03 | -4.4107684E-03 | 2.0721419E-03 | -4.9693636E-04 | 6.0417245E-05 | -2.8895998E-06 |
| 14 | 0 | -9.3491478E-03 | 1.5857801E-03 | -1.4517031E-03 | 3.9557282E-04 | -3.9433394E-05 | 6.1625147E-06 | -1.0380918E-06 |
| 15 | 0 | -5.9158757E-03 | -1.364979E-03 | -4.3307293E-04 | 2.0795854E-04 | -1.976339E-05 | -8.0054344E-06 | 4.0543177E-06 |
| 16 | 0 | -9.4296012E-03 | 1.4718618E-03 | -2.7670962E-03 | 1.2355778E-03 | -3.1178186E-04 | 4.5844251E-05 | -3.6202731E-06 |
| 17 | 0 | -6.4574336E-03 | -2.689225E-03 | 7.3071517E-04 | -2.3342358E-04 | 7.7741607E-05 | -1.737534E-05 | 2.1646984E-06 |
| 18 | -0.103932 | 9.124294E-03 | -8.3784368E-03 | 3.0498325E-03 | -8.0761075E-04 | 1.3721986E-04 | -1.3725365E-05 | 6.6720032E-07 |
| 19 | 0 | 4.0494101E-03 | -8.2989894E-03 | 3.6581134E-03 | -1.0363292E-03 | 1.8543823E-04 | -2.1138508E-05 | 1.5278925E-06 |
| 20 | -0.88976 | -1.7306202E-02 | -3.9096479E-03 | 1.4303493E-03 | -3.0401687E-04 | 4.1898309E-05 | -3.5742074E-06 | 1.8835891E-07 |
| 21 | -1.06488 | -9.3993668E-03 | -3.4127694E-03 | 1.207439E-03 | -2.2495072E-04 | 2.9253503E-05 | -2.9109725E-06 | 2.1889164E-07 |
| 22 | -2.38289 | -2.1148227E-02 | 1.3888689E-03 | 1.0677893E-03 | -3.0819036E-04 | 3.8721846E-05 | -2.6898298E-06 | 1.0478775E-07 |
| 23 | 0 | -2.1906488E-02 | 2.2180114E-03 | 9.9022894E-05 | -6.0608328E-05 | 8.2426577E-06 | -6.3220416E-07 | 3.1491592E-08 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 |
| 14 | 4.9909905E-08 | 0 | 0 | 0 | 0 |
| 15 | -6.2750298E-07 | 3.1697819E-08 | 0 | 0 | 0 |
| 16 | 1.1855407E-07 | 0 | 0 | 0 | 0 |
| 17 | -1.327964E-07 | 3.095105E-09 | 0 | 0 | 0 |
| 18 | -1.9178244E-09 | -1.0912091E-09 | 2.982987E-11 | 0 | 0 |
| 19 | -6.7563287E-08 | 1.6625394E-09 | -1.7394954E-11 | 0 | 0 |
| 20 | -6.0799655E-09 | 1.1401474E-10 | -1.0002092E-12 | 0 | 0 |
| 21 | -1.1580037E-08 | 3.9398587E-10 | -7.6004064E-12 | 6.2481602E-14 | 0 |
| 22 | -1.9174412E-09 | -3.29614E-12 | 6.868272E-13 | -7.5646637E-15 | 0 |
| 23 | -1.0646002E-09 | 2.4481128E-11 | -3.7000261E-13 | 3.3463242E-15 | -1.3876019E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.87 | mm | 0.0315 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.32 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.62 | mm | 0.213 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -113.68 | mm | 0.909 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.23 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.22 | mm | 0.114 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.02 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -467.19 | mm | 3.74 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 101.68 | mm | 0.813 | printed | TABLE-US-00009 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 24.55 | mm | 0.196 | printed | TABLE-US-00009 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -7.19 | mm | 0.0575 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
