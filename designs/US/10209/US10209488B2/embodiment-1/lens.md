# Wide-angle lens, 5 elements, 2.35 mm, f/2.42

- lens: US10209488B2/embodiment-1
- source: US10209488B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 2.42
- half_field_deg: 52.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.35 mm at f/2.42, with a half field of 52.6 degrees.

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
- Half field: 52.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.744 | 0.317 | 1.545 / 56 | element 1, asphere |
| 2 | infinity | 0.813 | air | asphere |
| 3 | infinity | -0.031 | air | stop |
| 4 | 2.836 | 0.957 | 1.544 / 56 | element 2, asphere |
| 5 | -1.408 | 0.035 | air | asphere |
| 6 | 2.324 | 0.208 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.309 | 0.603 | air | asphere |
| 8 | -2.573 | 0.678 | 1.544 / 56 | element 4, asphere |
| 9 | -0.963 | 0.253 | air | asphere |
| 10 | 2.791 | 0.518 | 1.614 / 26 | element 5, asphere |
| 11 | 0.87 | 0.5 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.1708 | 3.0262E-01 | -2.1655E-01 | 1.4663E-01 | -6.4036E-02 | 1.5211E-02 | -1.7199E-03 | 0 |
| 2 | -90 | 3.7915E-01 | -1.7021E-01 | 1.3242E-01 | -5.2829E-02 | 1.4799E-01 | -1.0437E-01 | 0 |
| 4 | -51.004 | 2.7078E-01 | -6.0542E-01 | 8.6023E-01 | -6.1089E-01 | -3.3892E-01 | 0 | 0 |
| 5 | -1.0043 | 7.0805E-02 | -3.3054E-01 | 6.8644E-01 | -8.6665E-01 | 3.1945E-01 | 0 | 0 |
| 6 | 2.1557 | -2.9314E-01 | 8.6614E-02 | 2.4265E-01 | -7.9007E-01 | 8.4712E-01 | -3.8143E-01 | 0 |
| 7 | -1.3943 | -3.3125E-01 | 4.6043E-01 | -5.1962E-01 | 3.9193E-01 | -1.6811E-01 | 2.8977E-02 | 0 |
| 8 | 2.4823 | 9.9953E-02 | -2.1702E-01 | 3.3594E-01 | -9.8778E-02 | -1.4036E-01 | 1.2538E-01 | -3.1301E-02 |
| 9 | -1.2567 | 7.9311E-02 | -4.8876E-02 | -1.3484E-01 | 2.8458E-01 | -1.8456E-01 | 5.1294E-02 | -5.4937E-03 |
| 10 | -90 | -1.1726E-01 | -2.8947E-02 | 8.5574E-02 | -6.0654E-02 | 2.0489E-02 | -3.276E-03 | 1.9728E-04 |
| 11 | -6.0733 | -9.4628E-02 | 4.2183E-02 | -1.3023E-02 | 2.3495E-03 | -2.2114E-04 | 6.0509E-06 | 2.99E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.87 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.88 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
