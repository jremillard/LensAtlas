# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-10
- source: US8405915B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements and one aspheric surface. The focal
length is 81.6 mm at f/4.6, with a half field of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.9076 | 3.6 | 1.83481 / 42.7 | element 1 |
| 2 | 75.6303 | 8.5 | 1.49782 / 82.6 | element 2 |
| 3 | 442.7333 | 0.1 | air |  |
| 4 | 110.924 | 7.5 | 1.49782 / 82.6 | element 3 |
| 5 | -816.2615 | 11.0323 | air |  |
| 6 | 85.9708 | 3.2 | 1.84666 / 23.8 | element 4 |
| 7 | 62.0564 | 9 | 1.58913 / 61.2 | element 5 |
| 8 | 598.8161 | 2 | air |  |
| 9 | 884.9284 | 2 | 1.7905 / 45 | element 6, asphere |
| 10 | 71.3911 | 4.2 | air |  |
| 11 | -106.639 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 36.8443 | 6 | 1.80809 / 22.8 | element 8 |
| 13 | -267.9233 | 1.8 | air |  |
| 14 | -62.3635 | 1.7 | 1.804 / 46.6 | element 9 |
| 15 | 94.6941 | 48.6029 | air |  |
| 16 | 144.0036 | 4 | 1.744 / 44.8 | element 10 |
| 17 | -91.4279 | 0.1 | air |  |
| 18 | 64.8767 | 8.4 | 1.603 / 65.5 | element 11 |
| 19 | -64.8767 | 1.8 | 1.84666 / 23.8 | element 12 |
| 20 | 1898.9739 | 0.1 | air |  |
| 21 | 68.6533 | 2.3 | 1.48749 / 70.5 | element 13 |
| 22 | 136.9385 | 13.9941 | air |  |
| 23 | 129.025 | 1.3 | 1.62004 / 36.3 | element 14 |
| 24 | 57.4273 | 1.8 | air |  |
| 25 | -92.5865 | 3.1 | 1.79504 / 28.7 | element 15 |
| 26 | -27.0013 | 1.3 | 1.744 / 44.8 | element 16 |
| 27 | 332.0147 | 4.1 | air |  |
| 28 | infinity | 26.2541 | air | stop |
| 29 | 27.5541 | 4.2 | 1.48749 / 70.5 | element 17 |
| 30 | 167.5525 | 7.1 | air |  |
| 31 | 55.7759 | 1.3 | 1.7552 / 27.5 | element 18 |
| 32 | 18.2265 | 8.6 | 1.51823 / 58.9 | element 19 |
| 33 | -60.8589 | 6.1601 | air |  |
| 34 | -27.7779 | 1.3 | 1.804 / 46.6 | element 20 |
| 35 | 27.7779 | 5.6 | 1.78472 / 25.7 | element 21 |
| 36 | -84.52 | 45.657028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.1546E-06 | 2.2711E-10 | 6.5905E-13 | -2.0618E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 45.7684 | mm | 0.183 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
