# Miniature camera lens, 5 elements, 7.2 mm, f/2.65

- lens: US9989741B1/embodiment-9
- source: US9989741B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 2.65
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.2 mm at f/2.65, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.179 | air | stop |
| 2 | 4.084 | 1.696 | 1.545 / 56 | element 1, asphere |
| 3 | -3.944 | 0.101 | air | asphere |
| 4 | -3.573 | 1.21 | 1.614 / 26 | element 2, asphere |
| 5 | -11.555 | 0.058 | air | asphere |
| 6 | -122.969 | 0.4 | 1.559 / 40.4 | element 3, asphere |
| 7 | 7.259 | 0.294 | air | asphere |
| 8 | 2.063 | 0.908 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.217 | 0.528 | air | asphere |
| 10 | infinity | 1.105 | air |  |
| 11 | 3.192 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.328 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.1902 | -3.5178E-03 | -7.5917E-04 | -2.005E-03 | 7.4469E-04 | -5.8276E-06 | -1.347E-04 | 3.1608E-05 |
| 3 | 3.0786 | 3.5862E-03 | -8.4154E-03 | 3.6773E-03 | 6.9485E-04 | -7.7718E-04 | 1.2229E-04 | 9.9017E-06 |
| 4 | 1.5187 | 3.3459E-02 | -1.2972E-02 | 4.7318E-03 | 7.6601E-04 | -8.4713E-04 | 7.9965E-05 | 2.8059E-05 |
| 5 | 24.573 | 2.5278E-02 | -1.906E-02 | 2.0201E-02 | -7.9915E-03 | 1.4364E-03 | -1.8598E-04 | 3.6137E-05 |
| 6 | 90 | -1.6759E-02 | -5.7383E-03 | 1.5647E-02 | -2.2206E-03 | -2.4547E-03 | 1.0655E-03 | -1.1874E-04 |
| 7 | -90 | -4.3763E-02 | 1.2265E-02 | -1.3718E-03 | 2.4645E-04 | 2.8554E-05 | -8.1911E-05 | 2.3511E-05 |
| 8 | -4.4461 | -9.4649E-03 | -1.986E-03 | -4.9841E-03 | 1.7963E-03 | -3.2363E-04 | 3.5161E-05 | -1.1391E-05 |
| 9 | -1.5923 | -2.0819E-03 | -1.4675E-03 | -3.6836E-03 | 1.1837E-03 | 1.8113E-04 | -1.3829E-04 | 1.7814E-05 |
| 11 | -0.88375 | -6.5926E-02 | 1.1918E-02 | -1.168E-03 | 5.306E-05 | -6.4551E-06 | 1.9121E-06 | -1.8771E-07 |
| 12 | -0.79734 | -7.7908E-02 | 1.6962E-02 | -3.4903E-03 | 5.7218E-04 | -7.0381E-05 | 5.6409E-06 | -2.2066E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.25 | mm | 0.098 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.76 | mm | 0.142 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.85 | mm | 0.159 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
