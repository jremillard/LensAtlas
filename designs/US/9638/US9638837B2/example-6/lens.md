# Miniature camera lens, 5 elements, 2.94 mm, f/2.45

- lens: US9638837B2/example-6
- source: US9638837B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.94 mm at f/2.45, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.135 | 0.402 | 1.544 / 55.57 | element 1, asphere |
| 3 | -7.758 | 0.024 | air | asphere |
| 4 | 14.361 | 0.182 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.664 | 0.237 | air | asphere |
| 6 | 60.792 | 0.288 | 1.544 / 55.57 | element 3, asphere |
| 7 | -7.344 | 0.31 | air | asphere |
| 8 | -2.58 | 0.329 | 1.544 / 55.57 | element 4, asphere |
| 9 | -3.013 | 0.177 | air | asphere |
| 10 | 1.32 | 0.548 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.009 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.922 | 1.5E-01 | -1.096E-01 | 5.574E-01 | -1.784E+00 | 7.968E-01 | 0 | 0 |
| 3 | 0 | 3.445E-01 | -8.47E-01 | -1.35E-01 | 1.325E+00 | -1.202E+00 | 0 | 0 |
| 4 | -51.59 | 3.002E-01 | -3.382E-01 | -9.178E-01 | 1.536E+00 | 1.414E+00 | -1.325E+00 | 0 |
| 5 | 0 | 1.546E-02 | 5.754E-01 | -1.004E+00 | 9.362E-01 | 5.633E-01 | 5.135E-01 | 0 |
| 6 | 0 | -2.204E-01 | 2.471E-01 | 1.703E-01 | 8.341E-01 | -1.304E+00 | 1.425E+00 | 0 |
| 7 | 64.9 | -2.026E-01 | 1.008E-01 | 1.815E-01 | -4.455E-01 | 6.4E-01 | 1.016E+00 | 0 |
| 8 | -3.45 | 1.997E-01 | -7.705E-01 | 5.555E-01 | -3.66E-01 | -1.471E-01 | 2.387E-01 | -9.877E-01 |
| 9 | 1.976 | 8.264E-03 | 1.027E-01 | -1.898E-01 | 2.966E-02 | 1.682E-02 | 1.046E-02 | -2.218E-02 |
| 10 | -10.73 | -2.461E-01 | 1.12E-01 | -8.282E-03 | -6.046E-03 | -2.366E-03 | 2.666E-04 | 3.464E-04 |
| 11 | -4.867 | -1.64E-01 | 8.485E-02 | -3.173E-02 | 5.803E-03 | -6.067E-05 | -1.248E-04 | 8.594E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.88 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.38571): patent's ih 2.30 is the nominal value; the chief ray
  at 37.5 deg through the printed surfaces (which match the first reading) lands at 2.386.
