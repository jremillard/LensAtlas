# Zoom lens of plastic for a compact camera, 5 elements, 39 to 82.51 mm, f/4.4 to 6.8

- lens: US5493448A/example-8
- source: US5493448A
- example: Example 8 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 82.51
- f_number: 4.4 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 5 elements and 4 aspheric surfaces. The focal length is 39 to 82.51 mm at f/4.4 to 6.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 |
|---|---|---|---|---|
| 1 | 39 | 4.4 | 9.12 | 14.90302 |
| 2 | 60 | 6.3 | 3.21 | 37.15746 |
| 3 | 82.51 | 6.8 | 0.22 | 60.9878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.61 | 1.17 | 1.5387 / 40.2 | element 1, asphere |
| 2 | -50.62 | 0.2 | air | asphere |
| 3 | infinity | 5.32 | air | stop |
| 4 | 32.83 | 1.5 | 1.5949 / 30.7 | element 2 |
| 5 | 11.05 | 6.3 | 1.4938 / 56.9 | element 3 |
| 6 | -13.23 | d6 | air | asphere |
| 7 | -27.39 | 2.5 | 1.5949 / 30.7 | element 4 |
| 8 | -15.9 | 4.56 | air |  |
| 9 | -9.67 | 2 | 1.4938 / 56.9 | element 5, asphere |
| 10 | 82.07 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5413 | 3.021E-06 | 2.61E-06 | 1.113E-08 | 2.785E-10 | 4.123E-13 | -1.187E-13 |
| 2 | -0.2056 | 8.277E-05 | 3.343E-06 | 2.637E-08 | 8.159E-11 | -1.545E-12 | 1.204E-13 |
| 6 | -0.9713 | -3.134E-05 | -3.891E-07 | 1.916E-10 | -1.182E-11 | -2.309E-13 | -2.179E-15 |
| 9 | -0.7335 | -8.205E-06 | -2.467E-07 | 2.442E-09 | 3.581E-12 | -7.838E-13 | 6.153E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 82.51 | mm | 0.33 | printed | Example 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14.89 | mm | 0.1 | printed | Example 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.11 | mm | 0.1 | printed | Example 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.92 | mm | 0.1 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last set of aspheric terms is printed for R_6. Used here: on R_8 (surface 9), where the
  similar example 6 has it. There the light on the axis is sharp; on R_6 the edge ray misses by more
  than 50 mm.
- A coefficient of surface 1 is printed as 2.7859-10. Read as 2.785E-10.
- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
