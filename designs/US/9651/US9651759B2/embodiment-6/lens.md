# Miniature camera lens, 6 elements, 3.89 mm, f/2.7

- lens: US9651759B2/embodiment-6
- source: US9651759B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.7
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.89 mm at f/2.7, with a half field of 36.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.887 | 0.214 | 1.535 / 55.7 | element 1, asphere |
| 2 | 5.455 | 0.1 | air | asphere |
| 3 | infinity | 0.117 | air | stop |
| 4 | 1.679 | 0.647 | 1.535 / 55.7 | element 2, asphere |
| 5 | -3.692 | 0.1 | air | asphere |
| 6 | 19.907 | 0.451 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.534 | 0.721 | air | asphere |
| 8 | -3.581 | 0.257 | 1.535 / 55.7 | element 4, asphere |
| 9 | -5.192 | 0.037 | air | asphere |
| 10 | -3.079 | 0.337 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.367 | 0.1 | air | asphere |
| 12 | 1.38 | 0.879 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.151 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -87.251 | -1.433E-01 | -1.9046E-02 | 8.5666E-02 | -8.3949E-03 | -9.6049E-02 | 5.8185E-02 | 0 |
| 2 | -17.779 | -2.2231E-01 | 3.5246E-02 | 1.1766E-01 | -9.6455E-02 | 0 | 0 | 0 |
| 4 | -1.4597 | -5.4671E-02 | -1.7875E-02 | 4.595E-02 | -8.7186E-02 | 0 | 0 | 0 |
| 5 | -12.422 | -1.2484E-01 | 9.4619E-02 | -8.4095E-02 | -3.1584E-02 | 3.5299E-02 | -2.3935E-02 | 0 |
| 6 | -90 | -1.671E-01 | 1.6467E-01 | 9.4215E-03 | -1.1881E-01 | 6.5607E-02 | -3.6252E-03 | 0 |
| 7 | -7.7114 | -1.5962E-02 | -3.1341E-03 | 1.5271E-01 | -1.8831E-01 | 1.0691E-01 | -2.7535E-02 | 0 |
| 8 | -46.994 | -8.2084E-02 | -1.8353E-02 | -3.7407E-02 | -9.734E-03 | 8.3477E-03 | 6.6073E-02 | -3.9202E-02 |
| 9 | 6.2328 | -1.5565E-01 | 2.9002E-03 | 1.6382E-02 | 2.621E-02 | -7.3167E-03 | -1.8921E-03 | 0 |
| 10 | -88.525 | -9.7199E-02 | -7.5856E-02 | 1.3627E-01 | -4.6293E-02 | -1.1375E-02 | 3.2737E-03 | 1.1707E-03 |
| 11 | 1.6159 | 2.3314E-02 | -3.4616E-02 | 2.4167E-03 | 8.3492E-03 | -1.2961E-03 | -1.976E-03 | 6.7089E-04 |
| 12 | -10.713 | -1.1986E-01 | 4.9925E-02 | -3.9635E-02 | 2.1234E-02 | -5.8951E-03 | 8.5201E-04 | -5.2015E-05 |
| 13 | -5.641 | -5.4213E-02 | 2.0576E-02 | -8.4859E-03 | 2.28E-03 | -3.7061E-04 | 3.2301E-05 | -1.1702E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.86 | mm | 0.143 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.84 | mm | 0.183 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -103.31 | mm | 0.826 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 38.56 | mm | 0.308 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
