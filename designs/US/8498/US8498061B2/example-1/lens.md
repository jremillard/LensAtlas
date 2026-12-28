# Miniature camera lens, 5 elements, 4.32 mm, f/2.4

- lens: US8498061B2/example-1
- source: US8498061B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.32 mm at f/2.4.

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
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.699 | 0.63 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -12.145 | 0.05 | air | asphere |
| 4 | 3.731 | 0.28 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 1.483 | 0.62 | air | asphere |
| 6 | 111.675 | 0.29 | 1.6347 / 23.9 | element 3, asphere |
| 7 | infinity | 0.36 | air | asphere |
| 8 | -6.238 | 0.84 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.174 | 0.28 | air | asphere |
| 10 | -8.341 | 0.45 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 1.499 | 0.64 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.408752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.044504 | 4.0998E-03 | 3.7944E-03 | -5.0547E-03 | 4.2441E-03 | 0 | 0 |
| 3 | 18.502 | 2.8661E-02 | 5.8087E-02 | -1.0185E-01 | 4.9818E-02 | 0 | 0 |
| 4 | -29.604 | -5.9078E-02 | 1.8979E-01 | -2.5797E-01 | 1.5802E-01 | -3.4719E-02 | 0 |
| 5 | -5.4222 | 2.166E-02 | 1.0204E-01 | -9.4379E-02 | 4.9368E-02 | 0 | 0 |
| 6 | -30 | -1.201E-01 | -2.5758E-02 | 5.3737E-02 | 2.8385E-02 | -2.2037E-02 | -3.0444E-05 |
| 7 | 9.9872 | -1.0811E-01 | 1.1791E-02 | 4.2148E-03 | 3.0776E-02 | -1.1369E-02 | -4.6603E-04 |
| 8 | 8.2457 | 3.4187E-03 | 2.4714E-02 | -5.3839E-03 | -4.0527E-04 | 1.623E-04 | 0 |
| 9 | -4.2354 | -5.02E-02 | 5.2215E-02 | -1.14E-02 | 4.6422E-04 | 4.0043E-05 | 0 |
| 10 | 5.6545 | -3.7571E-02 | 7.5089E-03 | 1.3211E-03 | -2.706E-04 | -1.1663E-05 | 2.4727E-06 |
| 11 | -8.9122 | -5.9091E-02 | 1.6009E-02 | -3.525E-03 | 4.4081E-04 | -2.4547E-05 | 3.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.856 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
