# Camera lens, 4 elements, 2.79 mm, f/2.88

- lens: US7995293B2/example-1
- source: US7995293B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus, mobile terminal, method for manufacturing image pickup lens, and method for manufacturing
image pickup apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 2.79 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.77 | 0.33 | 1.515 / 56.4 | element 1, asphere |
| 2 | infinity | 0.3 | 1.52 / 62 | stop |
| 3 | infinity | 0.07 | 1.515 / 56.4 | element 2 |
| 4 | 1.908 | 0.3 | air | asphere |
| 5 | -2.62 | 0.07 | 1.569 / 34.7 | element 3, asphere |
| 6 | infinity | 1.02 | 1.52 / 62 |  |
| 7 | infinity | 0.39 | 1.569 / 34.7 | element 4 |
| 8 | 24.629 | 0.22 | air | asphere |
| 9 | infinity | 0.5 | 1.507 / 63.4 |  |
| 10 | infinity | -0.004972 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.62302 | 4.894E-02 | 3.2533E+00 | -2.8727E+01 | 1.4281E+02 | -3.485E+02 | 3.4181E+02 |
| 4 | -0.24858 | 3.0053E-01 | -1.1872E+00 | 1.6377E+01 | -3.4224E+01 | -7.5121E+01 | 5.4825E+02 |
| 5 | 5.2086 | -1.2015E+00 | 1.0311E+01 | -9.5679E+01 | 4.6605E+02 | -1.2393E+03 | 1.2637E+03 |
| 8 | 50 | -7.9958E-02 | 1.9777E-02 | -3.3745E-02 | 1.5522E-02 | -3.0347E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.55 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms.
