# Miniature camera lens, 5 elements, 3.74 mm, f/2.26

- lens: US8867150B2/example-3
- source: US8867150B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.26
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.26.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.058 | 0.65 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -9.02 | 0.01 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | 3.836 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.586 | 0.37 | air | asphere |
| 6 | 5.559 | 0.59 | 1.5447 / 56.2 | element 3, asphere |
| 7 | 14.763 | 0.33 | air | asphere |
| 8 | -5.429 | 0.78 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.083 | 0.05 | air | asphere |
| 10 | 11.291 | 0.7 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.068 | 0.69 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.288672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.25949 | -1.0133E-02 | -7.317E-05 | -2.3761E-02 | 2.3962E-02 | -1.4905E-02 | -6.3995E-04 |
| 2 | 34.446 | -2.3942E-02 | 1.5587E-01 | -3.4038E-01 | 3.8751E-01 | -2.6947E-01 | 8.0574E-02 |
| 4 | -40.063 | -5.3867E-02 | 2.7144E-01 | -4.0185E-01 | 2.3184E-01 | -6.9712E-03 | -2.8829E-02 |
| 5 | -5.6465 | -3.6735E-03 | 1.5984E-01 | -1.4018E-01 | 2.6575E-02 | -3.1314E-02 | 4.6107E-02 |
| 6 | 22.441 | -9.7452E-02 | -1.0596E-02 | 9.5993E-02 | -1.4519E-01 | 1.2204E-01 | -4.7878E-02 |
| 7 | 64.043 | -6.0378E-02 | 2.0747E-02 | -3.7375E-02 | 1.7684E-02 | 5.6102E-03 | -3.0805E-03 |
| 8 | 9.4596 | 2.1384E-02 | 9.0748E-03 | -1.25E-02 | -2.3154E-03 | 4.3863E-03 | -7.8189E-04 |
| 9 | -3.972 | -6.9429E-02 | 4.7066E-02 | -4.2746E-03 | 5.2099E-06 | -8.9641E-04 | 2.0058E-04 |
| 10 | -70.721 | -1.1412E-01 | 3.5921E-02 | -7.8558E-04 | -1.1947E-03 | 1.8849E-04 | -8.6671E-06 |
| 11 | -5.8466 | -6.2725E-02 | 1.8667E-02 | -4.3547E-03 | 5.4492E-04 | -2.4359E-05 | -1.8448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
