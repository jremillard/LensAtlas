# Miniature camera lens, 6 elements, 4.44 mm, f/2.1

- lens: US10310229B2/embodiment-6
- source: US10310229B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.1
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.44 mm at f/2.1, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.911 | 0.308 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.172 | 0.073 | air | asphere |
| 3 | 1.742 | 0.605 | 1.544 / 55.9 | element 2, asphere |
| 4 | 32.336 | 0.033 | air | asphere |
| 5 | infinity | 0.035 | air | stop |
| 6 | 6.672 | 0.2 | 1.671 / 19.3 | element 3, asphere |
| 7 | 2.777 | 0.452 | air | asphere |
| 8 | infinity | 0.51 | 1.671 / 19.3 | element 4, asphere |
| 9 | infinity | 0.447 | air | asphere |
| 10 | infinity | 0.476 | 1.639 / 23.3 | element 5, asphere |
| 11 | infinity | 0.273 | air | asphere |
| 12 | 3.021 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.691 | 0.28 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.33098 | -3.0693E-02 | -5.0313E-03 | -3.6581E-02 | 4.0373E-02 | -1.6004E-02 | 2.1542E-03 | 7.1206E-05 |
| 2 | -0.97672 | -6.7929E-02 | -5.2288E-02 | 6.3529E-02 | 7.9791E-03 | -2.7892E-02 | 1.0135E-02 | -8.169E-04 |
| 3 | -0.87242 | -1.4272E-02 | -2.9823E-02 | 5.4886E-02 | 4.299E-03 | -1.976E-02 | 3.9181E-03 | 0 |
| 4 | -89.099 | -5.5246E-02 | 1.2264E-01 | -2.3226E-01 | 2.8981E-01 | -1.9344E-01 | 5.0726E-02 | 0 |
| 6 | -14.442 | -9.7927E-02 | 2.5231E-01 | -2.9202E-01 | 2.856E-01 | -1.7578E-01 | 4.8801E-02 | 0 |
| 7 | -17.497 | 4.6462E-02 | 9.3545E-02 | -7.5603E-02 | 1.229E-01 | -1.3356E-01 | 7.8198E-02 | 0 |
| 8 | -77.796 | -7.0353E-02 | 1.2682E-02 | 5.0025E-03 | -3.8969E-02 | 5.6985E-02 | -3.1323E-02 | 1.2157E-03 |
| 9 | 20 | -5.8015E-02 | -7.3117E-03 | 3.2088E-02 | -3.5555E-02 | 2.4515E-02 | -6.1625E-03 | 0 |
| 10 | -1 | -4.299E-02 | -4.361E-02 | 2.8042E-02 | -5.7556E-02 | 5.1654E-02 | -2.6524E-02 | 5.6334E-03 |
| 11 | -1 | -1.0338E-01 | 1.0272E-01 | -9.8537E-02 | 5.3786E-02 | -1.8346E-02 | 3.561E-03 | -2.894E-04 |
| 12 | -5.5423 | -2.5779E-01 | 1.5532E-01 | -5.5913E-02 | 1.2602E-02 | -1.7171E-03 | 1.2981E-04 | -4.2214E-06 |
| 13 | -5.9017 | -9.6984E-02 | 4.2408E-02 | -1.3704E-02 | 2.9463E-03 | -4.0164E-04 | 3.0558E-05 | -9.7746E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.64 | mm | 0.165 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.24 | mm | 0.0579 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.8 | mm | 0.0704 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
- Lenses 4 and 5 have flat base radii (printed focal length Infinity) and act only through their
  aspheric terms.
