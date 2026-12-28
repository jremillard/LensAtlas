# Miniature camera lens, 3 elements, 3.69 mm, f/3.6

- lens: US7218461B2/example-3
- source: US7218461B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.69 mm at f/3.6.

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
| 1 | 1.086 | 0.9 | 1.5318 / 56 | element 1, asphere |
| 2 | 1.817 | 0.1 | air | asphere |
| 3 | infinity | 0.44 | air | stop in the patent, stop |
| 4 | -1.439 | 1.07 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.869 | 0.64 | air | 4 in the patent, asphere |
| 6 | -1.147 | 0.74 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -4.48 | 0.531882 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.33874 | -3.6762E-03 | -4.5624E-02 | 4.7734E-02 | 1.7201E-02 | -8.0754E-02 |
| 2 | 8.9445 | -4.6345E-02 | 5.8014E-01 | -5.2774E+00 | 1.3379E+01 | 0 |
| 4 | 0.12909 | -3.1507E-01 | 3.7554E-01 | -1.7354E+00 | 2.476E+00 | 0 |
| 5 | -2.2085 | -2.6263E-01 | 1.4216E-01 | -9.6881E-02 | 5.9664E-03 | 1.5937E-02 |
| 6 | -1.4645 | 1.0361E-01 | -1.9652E-02 | 3.3291E-03 | -7.2484E-04 | 5.8474E-05 |
| 7 | -50 | -6.3855E-02 | 2.0631E-02 | -4.7247E-03 | 7.2456E-04 | -6.2998E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.53 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.295 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
