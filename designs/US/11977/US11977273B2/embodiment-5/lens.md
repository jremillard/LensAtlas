# Miniature camera lens, 3 elements, 1.22 mm, f/2.2

- lens: US11977273B2/embodiment-5
- source: US11977273B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.22
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens system and photographing module". It has 3
elements and 6 aspheric surfaces. The focal length is 1.22 mm at f/2.2, with a half field of 39
degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.049 | air | stop |
| 2 | 0.638 | 0.241 | 1.544 / 56 | element 1, asphere |
| 3 | 8.318 | 0.153 | air | asphere |
| 4 | -0.283 | 0.138 | 1.643 / 22.5 | element 2, asphere |
| 5 | -0.299 | 0.025 | air | asphere |
| 6 | 2.373 | 0.237 | 1.544 / 56 | element 3, asphere |
| 7 | 1.502 | 0.634 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.3259 | 8.477E-01 | 4.296E+01 | -1.1677E+03 | 7.8794E+03 | 8.0877E+04 | -1.719E+06 | 7.9675E+06 |
| 3 | 486.45 | -2.3605E+00 | -2.5585E+01 | -1.5862E+02 | 2.2662E+03 | 5.8761E+03 | -1.757E+04 | -6.27E+05 |
| 4 | -0.52581 | -7.251E-01 | 4.4675E+01 | 1.0083E+03 | -1.009E+03 | -1.09E+05 | 7.473E+05 | -1.473E+06 |
| 5 | -2.9699 | -6.5713E+00 | 5.1545E+01 | 3.2966E+02 | 1.2557E+03 | -1.862E+04 | -7.172E+04 | 4.8428E+05 |
| 6 | 12.916 | -8.3139E-01 | 2.9802E+00 | -1.0549E+01 | -8.5934E+00 | 3.8486E+01 | 2.9541E+02 | -6.4886E+02 |
| 7 | -47.695 | -1.8677E+00 | 1.0621E+01 | -4.1973E+01 | 7.0757E+01 | 6.7321E+01 | -4.8144E+02 | 5.7539E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 0.88 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.849415). The patent means something else, or the number was misread.
