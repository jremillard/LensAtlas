# Miniature camera lens, 5 elements, 5.915 mm, f/2.7

- lens: US10310235B2/embodiment-1
- source: US10310235B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.915
- f_number: 2.7
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera lens". It has 5
elements and 10 aspheric surfaces. The focal length is 5.915 mm at f/2.7, with a half field of 23.9
degrees.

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
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.45 | air | stop in the patent, stop |
| 2 | 1.46909 | 0.724 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -97.87351 | 0.066 | air | 2 in the patent, asphere |
| 4 | -54.22629 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.88111 | 0.692 | air | 4 in the patent, asphere |
| 6 | 4.96792 | 0.264 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | 9.93591 | 0.664 | air | 6 in the patent, asphere |
| 8 | 3142.98484 | 0.232 | 1.5352 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | 4.10777 | 1.026 | air | 8 in the patent, asphere |
| 10 | -5.22644 | 0.587 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -25.84008 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.335 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0086735 | -1.2323E-02 | 1.7536E-02 | -2.4178E-02 | 2.0821E-02 | -3.6587E-03 | -2.0911E-03 | -1.1989E-03 |
| 3 | 0 | 2.4401E-02 | 3.0419E-03 | 3.2671E-02 | -1.441E-02 | -1.2145E-02 | -2.0625E-02 | 1.6008E-02 |
| 4 | 0 | 4.3728E-02 | 1.1274E-02 | 1.3265E-02 | -1.0678E-02 | -1.0656E-02 | -9.7015E-03 | 1.2257E-02 |
| 5 | 5.7602 | -1.0598E-04 | 5.9892E-02 | -3.5666E-02 | -7.2355E-02 | 5.6554E-02 | 1.2063E-01 | -9.0166E-02 |
| 6 | -11.993 | -1.9557E-02 | -2.2789E-03 | 1.63E-03 | 2.1511E-02 | 1.7155E-02 | 1.2232E-02 | -1.8655E-02 |
| 7 | -129.41 | -3.3575E-02 | 2.3319E-02 | -5.0653E-02 | 5.5157E-02 | 4.6685E-02 | -3.553E-02 | 5.0137E-03 |
| 8 | -287140000 | -2.9209E-01 | 1.7166E-02 | 9.3567E-03 | -1.1947E-02 | 4.3915E-02 | -1.7831E-02 | -7.3727E-03 |
| 9 | -31.272 | -1.7418E-01 | 4.2926E-02 | 2.0269E-02 | 1.828E-03 | -7.3373E-03 | 1.8159E-03 | -1.8007E-04 |
| 10 | 4.0691 | -5.4363E-02 | 1.5829E-02 | -1.4295E-03 | -5.2179E-04 | 1.9064E-04 | 5.3442E-05 | -1.5122E-05 |
| 11 | -726.65 | -8.6713E-02 | 2.1476E-02 | -5.2977E-03 | 8.5595E-04 | -8.9084E-06 | -5.5188E-05 | 9.428E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.915 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.712 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.686 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.168 | mm | 0.0973 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.9 deg | 2.652 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
