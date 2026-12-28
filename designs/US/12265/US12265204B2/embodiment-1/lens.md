# Miniature camera lens, 6 elements, 3.685 mm, f/2.8

- lens: US12265204B2/embodiment-1
- source: US12265204B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.685
- f_number: 2.8
- half_field_deg: 35.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.685 mm at f/2.8, with a half field of
35.64 degrees.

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
- Half field: 35.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.102 | air | stop in the patent, stop |
| 2 | 1.808 | 0.832 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | -22.295 | 0.395 | air | 2 in the patent, asphere |
| 4 | -2.438 | 0.306 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | -3.833 | 0.05 | air | 4 in the patent, asphere |
| 6 | 12732.636 | 0.471 | 1.547 / 47.14 | 5 in the patent, element 3, asphere |
| 7 | 63353.187 | 0.106 | air | 6 in the patent, asphere |
| 8 | -1.823 | 0.3 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -3.312 | 0.073 | air | 8 in the patent, asphere |
| 10 | 1.86 | 0.486 | 1.5587 / 4.95 | 9 in the patent, element 5, asphere |
| 11 | -13.308 | 0.308 | air | 10 in the patent, asphere |
| 12 | 1.512 | 0.315 | 1.5464 / 47.02 | 11 in the patent, element 6, asphere |
| 13 | 0.763 | 0.218 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.64 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.7574E-02 | -1.0056E-01 | 1.269E+00 | -1.0719E+01 | 5.2978E+01 | -1.5843E+02 | 2.7915E+02 |
| 3 | 0 | -9.0994E-02 | -4.9306E-03 | -7.1302E-01 | 4.4456E+00 | -1.6997E+01 | 3.9576E+01 | -5.459E+01 |
| 4 | 0 | -1.3986E-02 | 1.5783E-01 | -2.9564E+00 | 1.4717E+01 | -4.1653E+01 | 7.1122E+01 | -7.0721E+01 |
| 5 | 0 | 2.8047E-01 | -1.0667E+00 | 4.1579E+00 | -1.489E+01 | 3.7792E+01 | -6.1817E+01 | 6.1278E+01 |
| 6 | 0 | 2.095E-01 | -1.7986E+00 | 8.4286E+00 | -2.7319E+01 | 5.6475E+01 | -7.2828E+01 | 5.5594E+01 |
| 7 | 0 | -2.3744E-01 | -1.5259E-01 | 1.8526E+00 | -5.2259E+00 | 8.2863E+00 | -8.4666E+00 | 5.5792E+00 |
| 8 | 0.96364 | -2.9546E-01 | 2.2302E+00 | -7.4982E+00 | 1.6934E+01 | -2.5429E+01 | 2.4695E+01 | -1.4788E+01 |
| 9 | 3.8677 | -4.1112E-01 | 1.6956E+00 | -4.5185E+00 | 7.9999E+00 | -9.2253E+00 | 6.8337E+00 | -3.118E+00 |
| 10 | -6.256 | 1.3527E-01 | -4.2497E-01 | 4.6723E-01 | -2.3585E-01 | -1.4277E-02 | 7.0045E-02 | -3.1035E-02 |
| 11 | -30 | 5.1407E-01 | -1.1706E+00 | 1.5139E+00 | -1.2399E+00 | 6.5016E-01 | -2.1865E-01 | 4.5678E-02 |
| 12 | -14.472 | -3.13E-01 | -4.3176E-02 | 2.4268E-01 | -1.6641E-01 | 5.5032E-02 | -9.7442E-03 | 8.5408E-04 |
| 13 | -4.5982 | -2.7201E-01 | 2.0197E-01 | -1.0049E-01 | 3.1379E-02 | -5.069E-03 | 1.7086E-05 | 1.4043E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.6479E+02 | 1.0316E+02 |
| 3 | 4.095E+01 | -1.283E+01 |
| 4 | 3.7195E+01 | -7.7916E+00 |
| 5 | -3.3304E+01 | 7.5992E+00 |
| 6 | -2.2593E+01 | 3.6757E+00 |
| 7 | -2.1696E+00 | 3.7736E-01 |
| 8 | 4.9497E+00 | -7.0917E-01 |
| 9 | 7.9469E-01 | -8.6429E-02 |
| 10 | 5.8257E-03 | -4.1663E-04 |
| 11 | -5.3988E-03 | 2.7693E-04 |
| 12 | -2.4054E-05 | -7.4629E-07 |
| 13 | -2.1774E-05 | 1.0895E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.685 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.162 | mm | 0.0253 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.941 | mm | 0.0875 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 29131.351 | mm | 233 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.954 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.309 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.64 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
  Something stays unclear, see below.
- The fifth lens has the Abbe number 4.95 as printed, which is evidently a misprint; the correct
  value is not given.
