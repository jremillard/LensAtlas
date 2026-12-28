# Miniature camera lens, 8 elements, 8.3 mm, f/1.89

- lens: US11579412B2/embodiment-1
- source: US11579412B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.3
- f_number: 1.89
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 8.3 mm at f/1.89, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.968 | air | stop |
| 2 | 2.95 | 1.03 | 1.545 / 56.1 | element 1, asphere |
| 3 | 12.194 | 0.053 | air | asphere |
| 4 | 22.438 | 0.33 | 1.65 / 21.5 | element 2, asphere |
| 5 | 7.185 | 0.291 | air | asphere |
| 6 | 10.58 | 0.484 | 1.545 / 56.1 | element 3, asphere |
| 7 | 18.634 | 0.165 | air | asphere |
| 8 | infinity | 0.361 | air |  |
| 9 | 182.995 | 0.366 | 1.669 / 19.5 | element 4, asphere |
| 10 | 33.026 | 0.324 | air | asphere |
| 11 | 223.613 | 0.527 | 1.545 / 56.1 | element 5, asphere |
| 12 | -15.876 | 0.894 | air | asphere |
| 13 | 23.606 | 0.614 | 1.607 / 26.6 | element 6, asphere |
| 14 | 20.508 | 0.468 | air | asphere |
| 15 | 5.793 | 1.032 | 1.566 / 37.4 | element 7, asphere |
| 16 | 5.226 | 0.735 | air | asphere |
| 17 | -26.103 | 0.744 | 1.534 / 55.9 | element 8, asphere |
| 18 | 7.157 | 0.257 | air | asphere |
| 19 | infinity | 0.3 | 1.517 / 64.2 |  |
| 20 | infinity | 0.542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21614 | -1.3079E-03 | 1.0874E-03 | -9.8956E-04 | 4.5839E-04 | -1.2516E-04 | 1.7846E-05 | -1.1158E-06 |
| 3 | -88.782 | 4.0868E-03 | 3.7378E-03 | -4.1068E-03 | 1.9725E-03 | -4.4937E-04 | 4.9233E-05 | -2.1254E-06 |
| 4 | 0 | 1.6476E-03 | 4.6173E-03 | -3.2778E-03 | 1.3372E-03 | -2.3704E-04 | 1.5098E-05 | 0 |
| 5 | 0 | 4.2418E-03 | -2.3841E-04 | 2.3566E-03 | -1.5178E-03 | 4.8746E-04 | -5.6333E-05 | 0 |
| 6 | -46.694 | -2.5224E-03 | 3.1125E-03 | -4.4751E-03 | 5.7002E-03 | -4.0715E-03 | 1.7796E-03 | -4.5441E-04 |
| 7 | 0 | -6.5295E-03 | -2.0648E-03 | 5.2499E-03 | -4.6741E-03 | 2.4632E-03 | -7.1917E-04 | 1.0738E-04 |
| 9 | 0 | -2.3947E-02 | 2.3905E-05 | -1.3907E-03 | 1.7772E-03 | -1.6648E-03 | 9.3665E-04 | -3.0754E-04 |
| 10 | 0 | -2.3283E-02 | 4.9268E-03 | -9.3775E-03 | 9.7459E-03 | -6.0473E-03 | 2.2652E-03 | -5.0013E-04 |
| 11 | 89.692 | -8.1927E-03 | -4.1975E-03 | 3.5489E-03 | -1.6453E-03 | 4.2169E-04 | -5.5015E-05 | 2.239E-06 |
| 12 | 0 | -6.7696E-03 | -5.1438E-03 | 3.9672E-03 | -1.7268E-03 | 4.7396E-04 | -8.1856E-05 | 8.6427E-06 |
| 13 | 0 | -1.7976E-05 | -4.3424E-03 | 1.4155E-03 | -4.3208E-04 | 8.3795E-05 | -9.6558E-06 | 6.0159E-07 |
| 14 | 0 | -8.3767E-03 | 6.974E-04 | -2.1023E-04 | 3.4915E-06 | 4.9336E-06 | -6.535E-07 | 3.6133E-08 |
| 15 | -0.24426 | -3.2977E-02 | 4.3454E-03 | -7.0387E-04 | 9.441E-05 | -8.0999E-06 | 4.3952E-07 | -1.4964E-08 |
| 16 | 0 | -2.8751E-02 | 3.8943E-03 | -6.972E-04 | 1.067E-04 | -1.0733E-05 | 6.6881E-07 | -2.5028E-08 |
| 17 | -1 | -2.8779E-02 | 4.6339E-03 | -4.505E-04 | 3.0085E-05 | -1.3906E-06 | 4.2774E-08 | -8.1314E-10 |
| 18 | 0 | -2.3564E-02 | 3.4148E-03 | -3.1164E-04 | 1.7566E-05 | -6.4331E-07 | 1.5865E-08 | -2.7E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 6.2818E-05 | -3.6381E-06 |
| 7 | -5.9356E-06 | 0 |
| 9 | 5.3987E-05 | -3.922E-06 |
| 10 | 5.9697E-05 | -2.9477E-06 |
| 11 | 1.8969E-07 | -1.5788E-08 |
| 12 | -5.0769E-07 | 1.2613E-08 |
| 13 | -1.5294E-08 | 0 |
| 14 | -9.4316E-10 | 9.488E-12 |
| 15 | 2.9525E-10 | -2.5815E-12 |
| 16 | 5.1607E-10 | -4.504E-12 |
| 17 | 8.4153E-12 | -3.5095E-14 |
| 18 | 3.0388E-12 | -1.7096E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.87 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.39 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.99 | mm | 0.352 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -60.29 | mm | 0.482 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 27.22 | mm | 0.218 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -278.2 | mm | 2.23 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -275.96 | mm | 2.21 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -10.44 | mm | 0.0835 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
