# Miniature camera lens, 4 elements, 3.56 mm, f/2.88

- lens: US8130455B2/example-3
- source: US8130455B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit, and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.56 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.403 | 0.49 | 1.5447 / 56.2 | element 1, asphere |
| 3 | 20.331 | 0.11 | air | asphere |
| 4 | 4.497 | 0.37 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.748 | 0.7 | air | asphere |
| 6 | -7.515 | 0.7 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.05 | 0.27 | air | asphere |
| 8 | -4.18 | 0.4 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 1.449 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.319517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.25074 | -1.6183E-02 | -1.7429E-03 | 2.3863E-02 | 7.6253E-02 | 0 | 0 |
| 3 | 30 | -5.4859E-02 | 1.5353E-01 | 2.0628E-01 | -2.4294E-02 | 0 | 0 |
| 4 | 16.83 | -1.2954E-01 | 2.1923E-01 | -3.4348E-02 | 4.337E-01 | -5.9055E-01 | 0 |
| 5 | -0.89671 | 5.6806E-03 | 1.1394E-01 | -5.6858E-02 | 3.6107E-01 | -3.2832E-01 | 0 |
| 6 | 5.3961 | -6.8512E-03 | 1.2358E-02 | -1.8069E-02 | 1.2878E-03 | 4.6095E-03 | 0 |
| 7 | -4.2635 | -9.3423E-02 | 9.9836E-02 | -3.5862E-02 | 1.3744E-02 | -3.5524E-03 | 0 |
| 8 | 2.1597 | -9.416E-02 | 6.6952E-02 | -7.2134E-03 | -3.9864E-03 | 1.3986E-03 | -1.4049E-04 |
| 9 | -12.177 | -1.1131E-01 | 4.5109E-02 | -1.4685E-02 | 2.8257E-03 | -3.1266E-04 | 1.7147E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.32 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
