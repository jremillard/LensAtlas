# Wide-angle lens, 4 elements, 0.93 mm, f/2.06

- lens: US11307385B2/embodiment-5
- source: US11307385B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.93
- f_number: 2.06
- half_field_deg: 52.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.93 mm at f/2.06, with a half field of 52.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.021 | 0.268 | 1.545 / 56.1 | element 1, asphere |
| 2 | -1.83 | 0.743 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | -6.575 | 0.216 | 1.584 / 28.2 | element 2, asphere |
| 5 | 1.633 | 0.057 | air | asphere |
| 6 | 0.688 | 0.744 | 1.544 / 56 | element 3, asphere |
| 7 | -0.433 | -0.224 | air | asphere |
| 8 | infinity | 0.254 | air |  |
| 9 | 3.667 | 0.306 | 1.68 / 18.4 | element 4, asphere |
| 10 | 0.571 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.489 | 7.3943E-01 | -9.9031E-01 | 1.0581E+00 | -6.2406E-01 | 1.468E-01 | 4.4414E-02 | -2.7757E-02 |
| 2 | -28.509 | 1.3534E+00 | -1.96E+00 | 3.4308E+00 | -7.8171E+00 | 2.0244E+01 | -2.5907E+01 | 1.1271E+01 |
| 4 | -22.051 | -1.9047E+00 | 6.4315E+00 | -6.9181E+01 | 6.4677E+01 | 4.8706E+02 | 0 | 0 |
| 5 | 3.1029 | -3.7266E+00 | 9.607E+00 | 3.6021E+01 | -7.4633E+02 | 3.61E+03 | -6.1634E+03 | 0 |
| 6 | -2.6319 | -1.5234E+00 | 9.5611E+00 | -3.594E+01 | 7.4425E+01 | -6.374E+01 | 0 | 0 |
| 7 | -5.7038 | -1.4328E+00 | 1.5245E+00 | 1.8165E+01 | -1.0054E+02 | 2.1317E+02 | -1.6601E+02 | 0 |
| 9 | -85.724 | 1.6017E+00 | -2.9811E+01 | 1.8735E+02 | -7.3514E+02 | 1.6867E+03 | -1.9884E+03 | 9.0556E+02 |
| 10 | -6.0486 | -2.9254E-02 | -4.0804E+00 | 1.8985E+01 | -4.7541E+01 | 6.9842E+01 | -5.4666E+01 | 1.7309E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.64 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
