# Miniature camera lens, 4 elements, 2.703 mm, f/2.01

- lens: US11567296B2/embodiment-4
- source: US11567296B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.703
- f_number: 2.01
- half_field_deg: 39.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.703 mm at f/2.01, with a half field of
39.75 degrees.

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
- Half field: 39.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop in the patent, stop |
| 2 | 1.426 | 0.644 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 6.474 | 0.403 | air | 2 in the patent, asphere |
| 4 | -4.394 | 0.23 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 8.49 | 0.056 | air | 4 in the patent, asphere |
| 6 | -8.906 | 0.858 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.716 | 0.05 | air | 6 in the patent, asphere |
| 8 | 4.271 | 0.493 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 0.717 | 0.382 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.523 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.1596 | 2.6195E-01 | 1.3491E-01 | -2.1258E+00 | 8.0486E+00 | -1.9286E+01 | 2.778E+01 | -1.7616E+01 |
| 3 | 71.537 | -1.9032E-01 | 5.5613E-01 | -2.667E+00 | 7.3471E+00 | -1.9676E+01 | 3.4999E+01 | -2.6211E+01 |
| 4 | 24.538 | -5.0011E-01 | 3.9754E-01 | -2.4278E+00 | 1.1056E+01 | -2.9632E+01 | 4.485E+01 | -2.6771E+01 |
| 5 | -935.94 | -3.9242E-01 | 3.9976E-01 | -6.1644E-01 | 1.7112E+00 | -2.837E+00 | 2.7179E+00 | -1.053E+00 |
| 6 | 65.394 | -1.1846E-01 | 1.0404E-01 | 5.8618E-01 | -1.1836E+00 | 1.0437E+00 | -4.984E-01 | 1.1056E-01 |
| 7 | -3.7112 | -4.3583E-01 | 1.0276E+00 | -1.9491E+00 | 2.4773E+00 | -1.6979E+00 | 5.7736E-01 | -7.7499E-02 |
| 8 | -267.21 | -1.1706E-01 | -9.5612E-03 | 8.9382E-02 | -5.7659E-02 | 1.6046E-02 | -1.8574E-03 | 3.4521E-05 |
| 9 | -5.1768 | -1.5379E-01 | 1.1955E-01 | -7.3702E-02 | 3.0717E-02 | -7.9318E-03 | 1.1286E-03 | -6.7516E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.703 | mm | 0.0108 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.75 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
