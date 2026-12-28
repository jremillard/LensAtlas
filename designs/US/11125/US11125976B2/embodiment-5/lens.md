# Wide-angle lens, 4 elements, 1.19 mm, f/2.04

- lens: US11125976B2/embodiment-5
- source: US11125976B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.19
- f_number: 2.04
- half_field_deg: 65.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system comprising
four lenses of −−+−, +−+−, +++− or −++− refractive powers, image capturing unit and electronic
device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.19 mm at f/2.04, with a
half field of 65.8 degrees.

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
- Half field: 65.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.52 | 0.186 | 1.545 / 56.1 | element 1, asphere |
| 2 | -1.754 | 0.145 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | -4.398 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | -3.099 | 0.03 | air | asphere |
| 6 | -3.852 | 0.822 | 1.544 / 56 | element 3, asphere |
| 7 | -0.549 | 0.03 | air | asphere |
| 8 | 0.764 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 9 | 0.455 | 0.33 | air | asphere |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25.169 | 3.5799E-01 | -6.8343E-01 | 5.5696E-01 | -1.3731E-01 | -1.1578E-02 | 0 | 0 |
| 2 | -72.539 | 3.6014E-01 | -1.2548E+00 | 1.7284E+00 | -7.7396E-01 | 0 | 0 | 0 |
| 4 | 52.898 | 1.8884E-01 | -1.538E+01 | 1.2862E+02 | -7.6095E+02 | 0 | 0 | 0 |
| 5 | -95.951 | 1.956E+00 | -1.9289E+01 | 7.3309E+01 | -1.4084E+02 | 0 | 0 | 0 |
| 6 | -99 | 2.9465E+00 | -2.3758E+01 | 1.1072E+02 | -2.9306E+02 | 4.0786E+02 | -2.2833E+02 | 0 |
| 7 | -1.757 | -4.1326E-01 | -1.2501E+00 | 1.1502E+01 | -4.2757E+01 | 6.7539E+01 | -3.3172E+01 | 0 |
| 8 | -4.6011 | -7.5104E-01 | 3.4605E+00 | -1.5438E+01 | 3.8323E+01 | -5.4924E+01 | 4.1801E+01 | -1.2944E+01 |
| 9 | -3.3273 | -2.4398E-01 | -1.6036E-01 | 4.5116E-01 | -4.7238E-01 | 2.1901E-01 | -3.3361E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.02 | mm | 0.232 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.99 | mm | 0.12 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
