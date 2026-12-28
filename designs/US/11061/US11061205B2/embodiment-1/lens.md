# Miniature camera lens, 6 elements, 4.275 mm, f/1.9

- lens: US11061205B2/embodiment-1
- source: US11061205B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.275
- f_number: 1.9
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.275 mm at f/1.9, with a half field of
39.41 degrees.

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
- Half field: 39.405 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop in the patent, stop |
| 2 | 1.948 | 0.426 | 1.683 / 69.538 | 1 in the patent, element 1, asphere |
| 3 | 3.124 | 0.114 | air | 2 in the patent, asphere |
| 4 | 6.18 | 0.487 | 1.581 / 70 | 3 in the patent, element 2, asphere |
| 5 | 22.737 | 0.038 | air | 4 in the patent, asphere |
| 6 | 6.945 | 0.472 | 1.766 / 27.305 | 5 in the patent, element 3, asphere |
| 7 | 3.072 | 0.205 | air | 6 in the patent, asphere |
| 8 | 8.119 | 0.387 | 1.633 / 70.001 | 7 in the patent, element 4, asphere |
| 9 | -11.529 | 0.447 | air | 8 in the patent, asphere |
| 10 | -3.717 | 0.337 | 1.705 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.611 | 0.263 | air | 10 in the patent, asphere |
| 12 | 1.274 | 0.791 | 1.55 / 41.239 | 11 in the patent, element 6, asphere |
| 13 | 1.23 | 0.608 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.604 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15198 | -1.2438639E-02 | 6.19334E-03 | -1.2856191E-02 | 1.4513705E-02 | -9.721389E-03 | 3.966559E-03 | -1.082812E-03 |
| 3 | 3.3582 | -2.3346291E-02 | -4.6723045E-02 | 3.9482015E-02 | 6.56162E-03 | -1.2953172E-02 | 3.392484E-03 | -1.666146E-03 |
| 4 | 7.4151 | 2.2110692E-02 | -3.5197972E-02 | 6.313123E-03 | 4.3748591E-02 | -2.4095196E-02 | -9.7619E-04 | -1.01811E-05 |
| 5 | -1651.7 | -1.7223667E-02 | 1.4529808E-02 | -1.260806E-01 | 7.494245E-02 | 1.4833866E-02 | -1.4809209E-02 | 2.06949E-04 |
| 6 | 16.229 | -1.0866597E-01 | 4.623632E-03 | -3.7988987E-02 | -3.25212E-02 | 8.6477361E-02 | -3.1248055E-02 | 2.72991E-04 |
| 7 | -17.495 | -7.977781E-03 | 3.5854214E-02 | -1.3356883E-01 | 1.9477568E-01 | -1.2972297E-01 | 3.2881709E-02 | 6.90555E-04 |
| 8 | -55.619 | -2.3616411E-02 | -5.286859E-03 | 6.8318291E-02 | -6.1528172E-02 | -2.847024E-03 | 2.6789284E-02 | -1.0332606E-02 |
| 9 | 56.092 | -1.6751217E-02 | -7.4591933E-02 | 1.2757561E-01 | -9.7363633E-02 | 4.1642631E-02 | -7.29754E-03 | -1.60761E-04 |
| 10 | -29.918 | 1.0060352E-01 | -2.9315569E-01 | 3.951076E-01 | -4.3810539E-01 | 3.0500029E-01 | -1.1607969E-01 | 1.8014357E-02 |
| 11 | 10.153 | -1.1121307E-01 | 2.0777711E-01 | -2.625787E-01 | 1.746405E-01 | -6.5168383E-02 | 1.27E-02 | -9.8E-04 |
| 12 | -7.2837 | -1.1121307E-01 | 2.9253896E-02 | -3.47372E-03 | 4.12644E-05 | 4.61E-05 | 2.64E-06 | -1.04E-06 |
| 13 | -4.7998 | -1.2721092E-01 | 1.7755769E-02 | -2.728024E-03 | 1.79374E-04 | 2.31E-06 | -7.35E-07 | 1.49E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.275 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.405 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
