# Camera lens, 5 elements, 3.74 mm, f/1.79

- lens: US11333855B2/embodiment-9
- source: US11333855B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 1.79
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/1.79, with a half field of
38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3807 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5674 | 0.7763 | 1.546 / 56.11 | element 1, asphere |
| 2 | 8.4426 | 0.0832 | air | asphere |
| 3 | 12.1005 | 0.25 | 1.666 / 20.37 | element 2, asphere |
| 4 | 3.3012 | 0.2929 | air | asphere |
| 5 | 9.7853 | 0.4309 | 1.546 / 56.11 | element 3, asphere |
| 6 | 3411.4325 | 0.5167 | air | asphere |
| 7 | 26.2478 | 0.5824 | 1.546 / 56.11 | element 4, asphere |
| 8 | -2.2084 | 0.3273 | air | asphere |
| 9 | 2.0866 | 0.277 | 1.536 / 55.77 | element 5, asphere |
| 10 | 0.8178 | 0.2561 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.17 | |
| 12 | infinity | 0.4973 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2126 | -8.7109E-03 | 1.7758E-02 | -6.8614E-02 | 1.4862E-01 | -1.8254E-01 | 1.2387E-01 | -4.4460E-02 |
| 2 | -90.3510 | -8.1514E-02 | 2.0220E-01 | 1.1057E-01 | -2.5003E+00 | 9.2250E+00 | -1.7256E+01 | 1.7515E+01 |
| 3 | 97.1981 | -2.0638E-01 | 7.0465E-01 | -2.2332E+00 | 6.1728E+00 | -1.1350E+01 | 1.2527E+01 | -7.8928E+00 |
| 4 | 2.8491 | -1.3478E-01 | 2.3677E-01 | 8.1028E-01 | -6.1563E+00 | 1.8647E+01 | -3.1576E+01 | 3.0541E+01 |
| 5 | -99.0000 | -1.4966E-01 | -9.8013E-02 | 9.3924E-01 | -4.1372E+00 | 1.0371E+01 | -1.5962E+01 | 1.4763E+01 |
| 6 | 99.0000 | -1.2901E-01 | 1.8854E-03 | -4.0460E-02 | 1.9848E-01 | -6.3839E-01 | 1.1033E+00 | -1.0368E+00 |
| 7 | -99.0000 | -1.5503E-02 | -5.3656E-02 | 2.1497E-02 | 3.8237E-03 | -2.6676E-02 | 2.1037E-02 | -6.8587E-03 |
| 8 | -3.5321 | -4.8164E-02 | 1.9273E-02 | -3.7401E-03 | 2.3901E-04 | 7.5229E-07 | -8.7171E-07 | 4.6578E-08 |
| 9 | -43.3115 | -6.2798E-01 | 4.8191E-01 | -1.8853E-01 | 4.1177E-02 | -5.1864E-03 | 3.9076E-04 | -1.7559E-05 |
| 10 | -6.0479 | -3.1356E-01 | 2.9773E-01 | -2.1119E-01 | 1.1245E-01 | -4.2982E-02 | 1.1127E-02 | -1.8377E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 7.7384E-03 | -4.9383E-04 |
| 2 | -9.0945E+00 | 1.8824E+00 |
| 3 | 2.6045E+00 | -3.4833E-01 |
| 4 | -1.5604E+01 | 3.2493E+00 |
| 5 | -7.5332E+00 | 1.6557E+00 |
| 6 | 5.0818E-01 | -9.8937E-02 |
| 7 | 1.0242E-03 | -5.8057E-05 |
| 8 | -1.0491E-09 | 8.9884E-12 |
| 9 | 4.3816E-07 | -4.7167E-09 |
| 10 | 1.7427E-04 | -7.2208E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 17.97 | mm | 0.144 | printed | lens table of Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.76 | mm | 0.0301 | printed | lens table of Embodiment 9 in text.md |
| f_element5 | focal length of element 5 in air |  | -2.72 | mm | 0.0218 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
