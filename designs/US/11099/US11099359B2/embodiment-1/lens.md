# Miniature camera lens, 5 elements, 3.91 mm, f/1.88

- lens: US11099359B2/embodiment-1
- source: US11099359B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 12 aspheric surfaces. The focal length is 3.91 mm at f/1.88.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.397 | air | stop in the patent, stop |
| 2 | 1.4604 | 0.657 | 1.546 / 54.11 | 1 in the patent, element 1, asphere |
| 3 | 6.6742 | 0.082 | air | 2 in the patent, asphere |
| 4 | 7.3483 | 0.23 | 1.666 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.3613 | 0.3023 | air | 4 in the patent, asphere |
| 6 | -113.8785 | 0.3382 | 1.546 / 54.11 | 5 in the patent, element 3, asphere |
| 7 | 142.7573 | 0.1124 | air | 6 in the patent, asphere |
| 8 | infinity | 0.33 | 1.645 / 23.53 | 7 in the patent, asphere |
| 9 | infinity | 0.3385 | air | 8 in the patent, asphere |
| 10 | 25.0474 | 0.5733 | 1.546 / 54.11 | 9 in the patent, element 4, asphere |
| 11 | -1.1889 | 0.1594 | air | 10 in the patent, asphere |
| 12 | -2.8211 | 0.4 | 1.536 / 55.87 | 11 in the patent, element 5, asphere |
| 13 | 1.3471 | 0.5645 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.2924 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2306 | 8.5314E-02 | 4.4961E-03 | -2.9094E-02 | 5.1225E-02 | -6.1562E-02 | 3.4631E-02 | -1.4056E-02 |
| 3 | -4.5489 | -1.1206E-01 | 1.1736E-01 | -4.7056E-03 | -3.0192E-01 | 5.0758E-01 | -3.7559E-01 | 1.0379E-01 |
| 4 | -2.2629 | -1.4857E-01 | 3.2858E-01 | -3.1003E-01 | 2.0958E-01 | -5.0749E-02 | 0 | 0 |
| 5 | 0.3122 | -6.0413E-02 | 2.7784E-01 | -3.3743E-01 | 6.1028E-01 | -7.7804E-01 | 5.3028E-01 | 0 |
| 6 | -68.9 | -1.0612E-01 | -2.657E-01 | 1.4256E+00 | -4.7017E+00 | 8.5829E+00 | -8.3052E+00 | 3.3923E+00 |
| 7 | 2 | -1.4781E-01 | -6.1877E-02 | -7.5279E-03 | 1.1611E-01 | -1.5226E-02 | -1.2101E-01 | 8.8306E-02 |
| 8 | 1.9996 | -1.7235E-01 | 7.4691E-02 | -4.2489E-01 | 9.9643E-01 | -9.3451E-01 | 3.951E-01 | -6.2293E-02 |
| 9 | 1.9997 | -1.2968E-01 | 5.8657E-02 | -2.17E-01 | 3.9052E-01 | -2.8361E-01 | 9.4327E-02 | -1.2116E-02 |
| 10 | -68.9 | 1.8492E-02 | 1.8529E-02 | -1.0838E-01 | 7.5774E-02 | -3.4927E-02 | 1.1121E-02 | -1.4795E-03 |
| 11 | -7.2419 | -2.5036E-02 | 1.9424E-01 | -2.1297E-01 | 9.3711E-02 | -1.9417E-02 | 1.7451E-03 | -4.0307E-05 |
| 12 | -1.7061 | -6.9717E-02 | 2.739E-02 | 1.213E-03 | -1.4547E-03 | 1.2255E-04 | 1.4933E-05 | -1.9066E-06 |
| 13 | -11.1092 | -1.0563E-01 | 5.8639E-02 | -2.6657E-02 | 7.9612E-03 | -1.4633E-03 | 1.4673E-04 | -6.0272E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.49 | mm | 0.0759 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.86 | mm | 0.927 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 3.4 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
