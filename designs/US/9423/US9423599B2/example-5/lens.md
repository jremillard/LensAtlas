# Zoom lens, 10 elements, 1 to 1.5 mm

- lens: US9423599B2/example-5
- source: US9423599B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 1.5 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 120.516 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.25 | 0.908 | 0.084 | 1.53 | 0.000485 |
| 2 | 1.28 | not given | not given | 0.67 | 0.842 | 0.191 | 1.726 | 0.000311 |
| 3 | 1.5 | not given | not given | 0.403 | 0.717 | 0.288 | 1.844 | 0.000083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.967 | 0.235 | 1.491 / 57.58 | element 1, asphere |
| 2 | -3.09 | 0.686 | air | asphere |
| 3 | -3.747 | 0.077 | 1.4875 / 70.23 | element 2 |
| 4 | 1.233 | d4 | air |  |
| 5 | 2.506 | 0.221 | 1.834 / 37.16 | element 3 |
| 6 | -26.254 | d6 | air |  |
| 7 | 1.146 | 0.228 | 1.6031 / 60.64 | element 4 |
| 8 | -9.631 | d8 | air |  |
| 9 | -4.981 | 0.047 | 1.5174 / 52.43 | element 5 |
| 10 | 0.79 | 0.058 | air |  |
| 11 | 1.524 | 0.14 | 1.7725 / 49.6 | element 6 |
| 12 | -3.956 | 0.024 | air |  |
| 13 | -1.703 | 0.047 | 1.8052 / 25.42 | element 7 |
| 14 | 1.469 | 0.054 | air |  |
| 15 | 1.278 | 0.284 | 1.4875 / 70.23 | element 8 |
| 16 | 2.524 | 0.174 | air |  |
| 17 | 91.473 | 0.121 | 1.6584 / 50.88 | element 9 |
| 18 | -1.669 | 0.008 | air |  |
| 19 | 3.604 | 0.13 | 1.623 / 58.16 | element 10 |
| 20 | -3.191 | d20 | air |  |
| 21 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.70862 | 4.24969E-01 | 2.332E-01 | 9.83826E-02 | -3.69386E+00 | 8.16787E+00 | -8.40971E+00 | 4.96637E+00 |
| 2 | 5.30089 | 4.25593E-01 | 1.47667E-01 | -4.47129E-02 | -1.37843E+00 | 1.47021E+00 | 6.9086E-01 | -2.94357E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -2.56097E+00 | 1.8113E+00 | -7.01923E-01 | -3.1318E-01 | 3.61467E-01 | -8.6519E-02 |
| 2 | -3.30277E+00 | 3.27768E+00 | 9.69386E-01 | -2.91857E+00 | 1.53508E+00 | -2.62269E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 1.28 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 1.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 0.553 mm at position 1: no field angle is given for it.
- Image height 0.553 mm at position 2: no field angle is given for it.
- Image height 0.553 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, distance to the image, object distance.
