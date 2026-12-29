# Miniature camera lens, 5 elements, 5.13 mm

- lens: US8976466B2/example-2
- source: US8976466B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.13
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 5.13 mm.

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
- Field: image heights up to 3.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 2.466 | 0.82 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -17.844 | 0.13 | air | asphere |
| 4 | 7.183 | 0.3 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.175 | 0.46 | air | asphere |
| 6 | 5.332 | 0.63 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 28.938 | 0.81 | air | asphere |
| 8 | -2.856 | 0.64 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.315 | 0.26 | air | asphere |
| 10 | 9.157 | 0.87 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.575 | 0.86 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.865 | 4.9847E-03 | 1.70004E-03 | -2.3355E-05 | -6.65461E-04 | 0 | 0 |
| 3 | -74.21 | -6.69903E-03 | 2.93033E-02 | -2.36324E-02 | 4.79004E-03 | 0 | 0 |
| 4 | -121.991 | -3.91275E-02 | 6.97216E-02 | -4.85969E-02 | 1.08383E-02 | 0 | 0 |
| 5 | -8.352 | 1.42166E-03 | 4.17708E-02 | -2.61007E-02 | 5.50884E-03 | 0 | 0 |
| 6 | -45.007 | 1.22715E-02 | -1.95254E-02 | 9.76919E-03 | -1.50533E-03 | 0 | 0 |
| 7 | -620.583 | -4.84435E-03 | -2.75959E-03 | -2.93339E-03 | 7.95875E-04 | 0 | 0 |
| 8 | 0.084 | -7.53214E-03 | 8.40059E-03 | -1.709E-03 | -2.7391E-04 | -4.70115E-05 | 0 |
| 9 | -1.888 | -7.41935E-03 | -3.19839E-03 | 3.2657E-03 | -4.51553E-04 | -7.44909E-06 | 0 |
| 10 | -367.084 | -1.66804E-02 | 1.59274E-03 | 4.94652E-05 | -1.48995E-05 | -1.28361E-07 | 2.97799E-08 |
| 11 | -6.595 | -1.86693E-02 | 2.62509E-03 | -2.9914E-04 | 1.64284E-05 | -3.17449E-07 | -7.92194E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
