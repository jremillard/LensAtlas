# Wide-angle lens, 6 elements, 3.826 mm, f/2

- lens: US10156700B2/embodiment-7
- source: US10156700B2
- example: Embodiment 7, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.826
- f_number: 2
- half_field_deg: 45.01
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.826 mm at f/2,
with a half field of 45.01 degrees.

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
- Half field: 45.011 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.177 | air | stop |
| 2 | 2.451628472 | 0.456 | 1.565 / 58 | element 1, asphere |
| 3 | 7.593955211 | 0.605 | air | asphere |
| 4 | 9.20476938 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.101911628 | 0.081 | air | asphere |
| 6 | 8.266818278 | 0.72 | 1.565 / 58 | element 3, asphere |
| 7 | -25.5153165 | 0.284 | air | asphere |
| 8 | -4.110161954 | 0.741 | 1.565 / 58 | element 4, asphere |
| 9 | -1.10031385 | 0.057 | air | asphere |
| 10 | -0.852339838 | 0.399 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.109749857 | 0.05 | air | asphere |
| 12 | 2.197528479 | 0.892 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.019069274 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.708971 | 5.687816E-02 | -2.726341E-02 | 1.566366E-02 | -1.079401E-02 | 0 | 0 |
| 3 | 0.2366389 | -8.721802E-03 | -1.657761E-02 | 9.455618E-03 | -1.226395E-02 | 0 | 0 |
| 4 | -50 | -5.793894E-02 | -1.055616E-02 | -4.356157E-03 | -9.042318E-03 | 0 | 0 |
| 5 | -21.08209 | -4.239361E-02 | 1.344941E-02 | -1.287968E-02 | 2.260505E-03 | 0 | 0 |
| 6 | -50 | -4.739335E-02 | 9.539779E-03 | 4.180823E-03 | -1.93654E-03 | 0 | 0 |
| 7 | 50 | -3.104705E-02 | -4.275211E-03 | -1.116079E-03 | -1.320171E-03 | 0 | 0 |
| 8 | -8.505141 | -3.65336E-02 | -7.299408E-04 | -2.048637E-03 | -1.32217E-03 | 0 | 0 |
| 9 | -3.098627 | -5.896215E-02 | 8.525515E-04 | 2.330987E-03 | -5.259619E-04 | 0 | 0 |
| 10 | -3.307933 | -3.670965E-02 | 5.668904E-03 | -2.711504E-04 | -2.036266E-04 | -4.185495E-05 | -6.120895E-05 |
| 11 | -2.9653 | -1.310974E-02 | 8.713727E-04 | -4.868056E-04 | -9.688778E-05 | -1.134496E-05 | 1.120284E-05 |
| 12 | -18.96969 | -2.07599E-02 | 1.455101E-03 | -5.434359E-04 | 2.943673E-05 | 1.910955E-05 | -2.29183E-06 |
| 13 | -4.723456 | -1.628749E-02 | 2.125293E-03 | -2.267018E-04 | 2.292451E-06 | 1.263752E-06 | -7.065258E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.826 | mm | 0.0153 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.2089 | mm | 0.0497 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.5891 | mm | 0.0927 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.1367 | mm | 0.0891 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.4422 | mm | 0.0195 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.5421 | mm | 0.116 | printed | TABLE-US-00029 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.5196 | mm | 0.0362 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
