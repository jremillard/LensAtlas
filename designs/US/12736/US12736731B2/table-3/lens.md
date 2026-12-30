# Miniature camera lens, 6 elements, 1.19 mm

- lens: US12736731B2/table-3
- source: US12736731B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Visual optical system".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 28.47 from surface 1.
- Stop: 0.0324 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.8971 | 0.1139 | 1.537 / 56.14 | element 1, asphere |
| 2 | -3.9439 | 0.0489 | air | asphere |
| 3 | 0.9196 | 0.2128 | 1.537 / 56.14 | element 2, asphere |
| 4 | 3.2276 | 0.0851 | air | asphere |
| 5 | 1.2377 | 0.2717 | 1.537 / 56.14 | element 3, asphere |
| 6 | -8.3393 | 0.207 | air | asphere |
| 7 | -0.3149 | 0.1515 | 1.647 / 19.24 | element 4, asphere |
| 8 | -0.4692 | 0.01 | air | asphere |
| 9 | 0.8951 | 0.4377 | 1.537 / 56.14 | element 5, asphere |
| 10 | -1.8690 | 0.3224 | air | asphere |
| 11 | -0.4227 | 0.5605 | 1.647 / 19.24 | element 6, asphere |
| 12 | -0.4125 | 0.01 | air | asphere |
| 13 | infinity | 0.21 | 1.510 / 64.17 | filter or cover glass |
| 14 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.0526E-01 | -2.9567E-02 | 5.2881E-03 | -1.1014E-03 | 2.9057E-04 | -9.9076E-05 | 1.1858E-04 |
| 2 | 0 | 1.3376E-01 | -1.2826E-03 | 4.8239E-03 | 7.0923E-04 | 4.9618E-06 | 1.1873E-04 | 2.7411E-05 |
| 3 | 0 | -6.917E-02 | 3.2731E-03 | -1.8313E-03 | 8.1852E-04 | -5.2455E-05 | -6.6983E-05 | -3.0012E-05 |
| 4 | 0 | -1.3702E-01 | 1.4958E-02 | -2.7438E-03 | 1.6981E-04 | 1.9994E-04 | -1.6533E-05 | -1.6581E-04 |
| 5 | 0 | -1.2304E-01 | 8.3106E-03 | -2.1731E-03 | 1.6432E-04 | -9.5161E-05 | 2.1381E-04 | -5.322E-05 |
| 6 | 0 | -1.572E-01 | 1.0676E-03 | 1.2574E-03 | 1.0963E-03 | -5.1214E-04 | 8.1594E-06 | 3.0593E-05 |
| 7 | -1 | 1.4872E-01 | 4.9153E-04 | 5.2141E-03 | -2.3034E-03 | 5.1327E-04 | 8.9561E-05 | -4.331E-05 |
| 8 | -1 | 1.935E-01 | 8.9586E-03 | 3.54E-03 | -2.048E-03 | 4.5103E-04 | 1.4897E-04 | 2.8094E-05 |
| 9 | 0 | -7.087E-01 | 2.0122E-02 | -2.044E-02 | -7.6845E-03 | -3.5196E-03 | -9.8084E-04 | -5.2444E-05 |
| 10 | 0 | -2.2359E-01 | 7.7737E-02 | -1.1219E-02 | -1.305E-02 | 3.5715E-03 | -4.4385E-04 | 1.3809E-04 |
| 11 | -1 | 4.7181E-01 | -3.6987E-02 | -2.0155E-02 | -1.0429E-02 | 1.2316E-03 | -4.6106E-03 | -4.7763E-04 |
| 12 | -1 | 1.1006E+00 | -1.9501E-01 | 3.4503E-03 | -1.7875E-02 | -8.5256E-03 | -6.6083E-03 | 2.1952E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of element 1 (surfaces 1 to 2) | alone in air | -2.19 | mm | 0.0131 | printed | TABLE-US-00009 |
| f2 | focal length of element 2 (surfaces 3 to 4) | alone in air | 2.32 | mm | 0.0139 | printed | TABLE-US-00009 |
| f3 | focal length of element 3 (surfaces 5 to 6) | alone in air | 2.03 | mm | 0.0122 | printed | TABLE-US-00009 |
| f4 | focal length of element 4 (surfaces 7 to 8) | alone in air | -2.41 | mm | 0.0145 | printed | TABLE-US-00009 |
| f5 | focal length of element 5 (surfaces 9 to 10) | alone in air | 1.19 | mm | 0.0071 | printed | TABLE-US-00009 |
| f6 | focal length of element 6 (surfaces 11 to 12) | alone in air | 1.17 | mm | 0.007 | printed | TABLE-US-00009 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- This is the camera that looks at the eye through the display optics; only its own six lenses are
  given here. The display optics in front (three lenses with folded light path in the display
  direction) are printed in the same table, but the unit of their aspheric terms is not. The printed
  focal length, 1.17, is that of the whole system, not of this camera. The focal length of the
  camera, 1.19 mm, is calculated.
- The object distance is calculated: the eye is 12.000 in front of the display optics, and these
  make a virtual image of it 28.47 in front of surface 1. The rays then meet within 0.04 of the
  printed image plane.
