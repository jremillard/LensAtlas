# Camera lens, 5 elements, 10.51 mm, f/2.72

- lens: US10310230B2/embodiment-6
- source: US10310230B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.51
- f_number: 2.72
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.51 mm at f/2.72, with a half field of 15.2 degrees.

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
- Half field: 15.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.118 | 2.014 | 1.545 / 56.1 | element 1, asphere |
| 2 | -10.333 | 0.198 | air | asphere |
| 3 | -6.091 | 0.23 | 1.614 / 26 | element 2, asphere |
| 4 | 3.972 | 0.282 | air | asphere |
| 5 | infinity | 0.073 | air | stop |
| 6 | 3.465 | 0.295 | 1.671 / 19.3 | element 3, asphere |
| 7 | 6.017 | 0.123 | air | asphere |
| 8 | 9.505 | 2.009 | 1.661 / 20.3 | element 4, asphere |
| 9 | 5.76 | 2.022 | air | asphere |
| 10 | 6.315 | 1.827 | 1.614 / 26 | element 5, asphere |
| 11 | 6.333 | 1.26 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.11785 | -3.2667E-04 | 7.6458E-04 | -2.8576E-04 | 5.5202E-05 | -2.6476E-06 | 0 | 0 |
| 2 | -10 | 1.268E-02 | 9.785E-03 | -1.2736E-02 | 6.4889E-03 | -1.5041E-03 | 1.2851E-04 | 0 |
| 3 | -3.9028 | 4.0763E-02 | -9.868E-03 | 4.8706E-04 | 6.5279E-04 | 2.2055E-04 | -2.185E-04 | 3.0972E-05 |
| 4 | 0.26296 | 1.7448E-03 | -1.2455E-02 | 1.8144E-02 | -1.016E-02 | 3.6552E-03 | -8.9821E-04 | 9.8123E-05 |
| 6 | -10 | -3.8447E-02 | 2.1598E-03 | 4.0171E-03 | -2.2867E-03 | 1.8237E-04 | 1.559E-04 | 0 |
| 7 | -0.056354 | -9.2473E-02 | 9.3551E-02 | -6.4604E-02 | 2.4249E-02 | -4.7975E-03 | 4.878E-04 | 0 |
| 8 | 3.9838 | -4.9885E-02 | 8.5703E-02 | -6.4017E-02 | 2.5575E-02 | -5.2139E-03 | 4.226E-04 | 0 |
| 9 | -10 | 5.85E-03 | 1.2856E-03 | 5.5963E-04 | -8.8274E-04 | 3.4327E-04 | -4.7843E-05 | 0 |
| 10 | -10 | -2.802E-03 | 5.0362E-04 | -3.1551E-05 | 5.2696E-06 | -3.8339E-07 | 0 | 0 |
| 11 | 1.8009 | -9.3754E-03 | 6.8433E-04 | -5.8642E-05 | 5.2865E-06 | -1.9268E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.51 | mm | 0.042 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.64 | mm | 0.0931 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.14 | mm | 0.225 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 91.36 | mm | 0.731 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
