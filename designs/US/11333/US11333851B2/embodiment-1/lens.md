# Miniature camera lens, 6 elements, 3.687 mm, f/2.1

- lens: US11333851B2/embodiment-1
- source: US11333851B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.687
- f_number: 2.1
- half_field_deg: 41.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.687 mm at f/2.1, with a half field of
41.24 degrees.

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
- Half field: 41.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 2.2 | 0.254 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.3 | 0.079 | air | 2 in the patent, asphere |
| 4 | 2.569 | 0.551 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.082 | 0.035 | air | 4 in the patent, asphere |
| 6 | -10.783 | 0.526 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.867 | 0.249 | air | 6 in the patent, asphere |
| 8 | 10.273 | 0.32 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 17.525 | 0.387 | air | 8 in the patent, asphere |
| 10 | -4.999 | 0.597 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.028 | 0.291 | air | 10 in the patent, asphere |
| 12 | 22.893 | 0.528 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.136 | 0.891 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7796 | -6.4869E-02 | -1.7682E-01 | 5.3076E-01 | -3.3161E-01 | -1.785E+00 | 3.3175E+00 | -1.6814E+00 |
| 3 | -7.741 | -1.1444E-01 | -9.8027E-03 | -3.5438E-02 | -4.3387E-02 | 6.7037E-02 | 1.2885E-01 | -1.6664E-01 |
| 4 | -2.6405 | -5.9287E-02 | 3.9852E-02 | -3.8396E-02 | 1.479E-01 | 4.4912E-02 | -1.3905E-01 | 1.8629E-02 |
| 5 | -0.51456 | 1.5031E-02 | -3.1877E-02 | 1.7216E-02 | 5.3605E-02 | 5.8675E-02 | -3.9699E-02 | -4.6028E-02 |
| 6 | 0 | -5.1698E-02 | -6.9396E-02 | 4.4961E-02 | 7.3471E-03 | 1.82E-04 | -6.9051E-02 | 4.0201E-02 |
| 7 | -11.212 | 3.7114E-03 | -2.6628E-03 | -1.2E-03 | -4.5832E-03 | -1.8083E-03 | 7.659E-04 | -1.1586E-03 |
| 8 | -14.912 | -1.0217E-01 | 2.9296E-02 | 1.5422E-02 | -7.2754E-04 | -1.8909E-03 | -9.2061E-04 | -1.7158E-03 |
| 9 | 0 | -1.0988E-01 | 1.7047E-03 | 1.0906E-03 | 5.8165E-03 | -6.8996E-04 | -8.2754E-04 | 1.3469E-03 |
| 10 | 6.7066 | -2.0703E-02 | -1.632E-02 | 4.8333E-03 | -4.4349E-03 | 1.0426E-03 | -2.5533E-04 | 1.1307E-04 |
| 11 | -3.1912 | -5.992E-02 | 2.0449E-02 | 4.6582E-03 | -1.7082E-03 | 3.0676E-05 | 1.669E-05 | 1.6922E-06 |
| 12 | 0 | -5.3894E-02 | 1.2781E-02 | -1.287E-03 | 8.0574E-05 | -3.0691E-06 | -2.0019E-07 | 2.4316E-08 |
| 13 | -5.8437 | -3.7062E-02 | 7.8693E-03 | -1.2557E-03 | 9.6674E-05 | -1.2194E-06 | -3.9614E-07 | 2.5411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.687 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.245 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
