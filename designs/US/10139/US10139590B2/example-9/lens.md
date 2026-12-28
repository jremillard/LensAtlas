# Miniature camera lens, 6 elements, 6.561 mm, f/1.6

- lens: US10139590B2/example-9
- source: US10139590B2
- example: Example 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.561
- f_number: 1.6
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.561 mm at f/1.6, with a
half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.1041 | 0.85 | 1.58913 / 61.13 | element 1 |
| 2 | 7.20431 | 1.723 | air |  |
| 3 | -1000 | 3.453 | 1.53156 / 55.12 | element 2, asphere |
| 4 | -9.02103 | 2.328 | air | asphere |
| 5 | infinity | 0.974 | air | stop |
| 6 | 11.32842 | 3.6 | 1.755 / 52.32 | element 3 |
| 7 | -11.32842 | 0.251 | air |  |
| 8 | 8.53276 | 1.172 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 3.22088 | 0.741 | air | asphere |
| 10 | 8.38183 | 3.629 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -7.68288 | 0.757 | air | asphere |
| 12 | 10.17482 | 1.273 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 5.32033 | 0.5 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.791 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.9999576 | 4.8930671E-19 | -1.5513667E-04 | -8.8362056E-04 | 6.6557494E-04 | -1.3116044E-04 | -6.2736471E-05 | 3.079442E-05 |
| 4 | -5.7260137 | -4.4408921E-19 | -1.0929871E-03 | -2.1770563E-04 | 8.3897143E-05 | 6.5856857E-05 | -3.8979524E-05 | 1.6664275E-06 |
| 8 | -4.1949383 | 0 | -7.7891815E-03 | -2.7438018E-03 | 2.1121789E-03 | -1.8988314E-04 | -2.1720469E-04 | 8.005924E-05 |
| 9 | -0.72347702 | 0 | -1.3863581E-02 | -2.8909395E-03 | 2.4978266E-03 | 1.1711152E-04 | -4.1996307E-04 | 7.1830006E-05 |
| 10 | 0.0884169 | 4.4561791E-18 | -2.9202389E-04 | -3.0270732E-04 | 9.8640063E-05 | -4.5534526E-05 | -4.6249988E-05 | 4.6876363E-05 |
| 11 | -5.915208 | -2.5090343E-18 | -2.1877042E-03 | -7.4501025E-04 | 1.2258394E-03 | 1.2619031E-05 | -2.5821351E-04 | 5.7751667E-05 |
| 12 | -0.08392867 | -3.4731508E-18 | -6.4858467E-03 | -2.9508051E-03 | -6.3368766E-04 | 3.4016607E-03 | -1.3193866E-03 | -4.870957E-04 |
| 13 | -1.68889559 | 7.1062946E-18 | -7.4337374E-03 | -1.0602737E-03 | 1.1813074E-03 | -5.9775725E-05 | -8.1016764E-05 | 1.2375254E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 4.031147E-07 | -2.0705051E-06 | 1.666294E-07 | 6.418238E-08 | -7.8360473E-09 | -7.9852786E-10 | 1.1543761E-10 |
| 4 | 3.4125827E-06 | -5.9422873E-07 | -1.0487441E-07 | 2.8449829E-08 | 7.4449014E-10 | -4.2604966E-10 | 1.1243345E-11 |
| 8 | 5.8866513E-06 | -7.4975245E-06 | 4.5360057E-07 | 3.0335696E-07 | -3.3450357E-08 | -4.5669248E-09 | 5.9733694E-10 |
| 9 | 4.2914292E-05 | -1.2396322E-05 | -2.1770217E-06 | 7.5884252E-07 | 4.2066041E-08 | -1.6585832E-08 | 7.7384212E-11 |
| 10 | 5.191825E-06 | -5.9619194E-06 | -1.6188278E-07 | 2.7593094E-07 | 1.760939E-09 | -4.5558196E-09 | -1.6349449E-12 |
| 11 | 2.0687125E-05 | -8.5249452E-06 | -2.3926742E-07 | 4.5631944E-07 | -3.8641368E-08 | -8.5566158E-09 | 1.2107243E-09 |
| 12 | 4.1348589E-04 | -2.9931602E-05 | -3.8501061E-05 | 9.0645818E-06 | 7.2439751E-07 | -4.2543878E-07 | 3.6109538E-08 |
| 13 | 1.0201455E-06 | -3.1955005E-07 | 3.3840844E-08 | 5.8832804E-09 | -2.4667754E-09 | -4.015149E-11 | 3.8487625E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.561 | mm | 0.0262 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.885 | mm | 0.0155 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
