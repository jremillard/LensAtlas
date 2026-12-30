# Zoom lens of plastic for a compact camera, 6 elements, 39 to 82.6 mm, f/4.4 to 6.6

- lens: US5493448A/example-1
- source: US5493448A
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 82.6
- f_number: 4.4 to 6.6
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 6 elements and 3 aspheric surfaces. The focal length is 39 to 82.6 mm at f/4.4 to 6.6. The table
gives 3 positions.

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

| position | focal length | F-number | d9 | d13 |
|---|---|---|---|---|
| 1 | 39 | 4.4 | 11.43 | 15.20506 |
| 2 | 60 | 6.3 | 3.91 | 39.59447 |
| 3 | 82.6 | 6.6 | 0.1 | 65.69191 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.25 | 1.5 | 1.5949 / 30.7 | element 1, asphere |
| 2 | -80.44 | 3.33 | air | asphere |
| 3 | infinity | 2.51 | air | stop |
| 4 | -81.95 | 1.5 | 1.5949 / 30.7 | element 2 |
| 5 | 24.91 | 0.05 | air |  |
| 6 | 22.92 | 3.3 | 1.4938 / 56.9 | element 3 |
| 7 | -22.68 | 0.2 | air |  |
| 8 | -140.58 | 3.3 | 1.4938 / 56.9 | element 4 |
| 9 | -16.55 | d9 | air |  |
| 10 | -67.64 | 2.5 | 1.5949 / 30.7 | element 5 |
| 11 | -18.43 | 3.2 | air |  |
| 12 | -10.94 | 2 | 1.5387 / 40.2 | element 6, asphere |
| 13 | 53.26 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.154E-06 | 8.379E-07 | 3.433E-09 | 9.794E-12 | -3.311E-12 | 3.037E-14 |
| 2 | 0 | 8.732E-05 | 1.241E-06 | 1.112E-08 | -1.748E-10 | 1.57E-12 | 1.056E-14 |
| 12 | -1 | -2.376E-05 | 5.626E-08 | -3.937E-09 | 1.637E-11 | 2.414E-13 | -1.88E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 82.6 | mm | 0.41 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 15 | mm | 0.35 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.4 | mm | 0.35 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.9 | mm | 0.35 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 (R_3 in the patent) is printed as 81.95. Used here: -81.95. With the minus
  sign, which examples 2, 3, 4 and 7 have there too, the focal lengths fit within 0.4 %; with the
  plus sign they are off by half.
- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
