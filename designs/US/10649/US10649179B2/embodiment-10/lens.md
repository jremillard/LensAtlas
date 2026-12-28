# Wide-angle lens, 6 elements, 2.18 mm, f/2.25

- lens: US10649179B2/embodiment-10
- source: US10649179B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.25
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.18 mm at f/2.25, with a half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.224 | 0.465 | 1.545 / 56 | element 1, asphere |
| 2 | 1.751 | 0.313 | air | asphere |
| 3 | 1.453 | 0.392 | 1.584 / 28.2 | element 2, asphere |
| 4 | 2.354 | 0.302 | air | asphere |
| 5 | infinity | 0.028 | air | stop |
| 6 | 4.401 | 0.609 | 1.545 / 56 | element 3, asphere |
| 7 | -2.044 | 0.191 | air | asphere |
| 8 | -99.204 | 0.828 | 1.545 / 56 | element 4, asphere |
| 9 | -0.964 | 0.115 | air | asphere |
| 10 | -0.584 | 0.355 | 1.671 / 19.5 | element 5, asphere |
| 11 | -1.045 | 0.396 | air | asphere |
| 12 | 1.592 | 0.699 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.294 | 0.65 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.075 | 9.8916E-02 | -4.5364E-02 | 1.867E-02 | -5.0294E-03 | 7.632E-04 | -4.7555E-05 | 0 |
| 2 | 0.20468 | 1.2976E-03 | 1.7217E-01 | -2.1531E-01 | 2.59E-01 | -9.8438E-02 | 0 | 0 |
| 3 | -7.2456 | 1.4808E-01 | -1.1543E-01 | 2.9022E-01 | -1.4018E-01 | -4.2324E-02 | 0 | 0 |
| 4 | -8.3313 | 1.6852E-01 | 2.5262E-03 | 1.2279E+00 | -2.8351E+00 | 3.1982E+00 | 0 | 0 |
| 6 | -11.631 | -4.3387E-03 | 1.3754E-01 | -5.9447E-01 | 1.0701E+00 | -7.1005E-01 | 0 | 0 |
| 7 | -5.8671 | -2.3213E-01 | -1.0762E-01 | 2.526E-01 | -2.3611E-01 | 4.9713E-02 | 0 | 0 |
| 8 | -12.244 | -1.29E-01 | -6.0444E-02 | 2.0976E-03 | 8.9558E-02 | -5.8447E-02 | 0 | 0 |
| 9 | -1.4337 | 3.2902E-01 | -9.3533E-01 | 1.1767E+00 | -9.4755E-01 | 3.9572E-01 | -5.332E-02 | 0 |
| 10 | -3.123 | -6.0579E-02 | -3.0656E-02 | 2.2539E-01 | -3.0232E-01 | 1.031E-01 | 0 | 0 |
| 11 | -6.0974 | -8.4092E-02 | 8.9882E-02 | 1.3855E-01 | -2.3448E-01 | 1.3609E-01 | -3.6264E-02 | 3.7264E-03 |
| 12 | -1.162 | -1.9664E-01 | 4.7851E-02 | -4.4689E-03 | -4.2152E-04 | 1.5307E-04 | -1.1309E-05 | 0 |
| 13 | -1.16 | -1.6205E-01 | 5.2465E-02 | -1.23E-02 | 1.8613E-03 | -1.6484E-04 | 6.3714E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -72.01 | mm | 0.576 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -73.2181): nearly afocal meniscus, printed -72.01
  (1.7% off) is within its sensitivity to the rounded data.
