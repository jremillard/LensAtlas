# Zoom lens, 6 elements, 3.4 to 25.6 mm, f/4.1 to 5.8

- lens: US6028717A/embodiment-2
- source: US6028717A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 25.6
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 3.4 to 25.6 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.4 | 4.1 | 0.8 | 9.171 | 1 | 1.906709 |
| 2 | 9.3 | 4.9 | 6.167 | 4.182 | 3.122 | 1.906098 |
| 3 | 25.6 | 5.8 | 12.484 | 0.883 | 2.603 | 1.901258 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.57 | 0.6 | 1.8335 / 21 | element 1 |
| 2 | 10.06 | 0.238 | air |  |
| 3 | 10.866 | 2.314 | 1.7725 / 49.77 | element 2 |
| 4 | -271.014 | d4 | air |  |
| 5 | 23.516 | 0.6 | 1.7725 / 49.77 | element 3 |
| 6 | 2.671 | 0.884 | air |  |
| 7 | 2.887 | 1.106 | 1.8335 / 21 | element 4, asphere |
| 8 | 2.886 | d8 | air | asphere |
| 9 | infinity | 1.367 | air | stop |
| 10 | 2.296 | 1.617 | 1.48749 / 70.44 | element 5 |
| 11 | -32.186 | 0.614 | air |  |
| 12 | 4.838 | 0.584 | 1.8335 / 21 | element 6, asphere |
| 13 | 2.994 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.5168 / 64.2 | filter and cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -4.8772E-03 | -1.3966E-03 | 4.182E-04 | -3.9409E-05 | -6.0915E-08 |
| 8 | 0 | -1.0819E-02 | -2.334E-03 | 1.5596E-03 | -3.4466E-04 | 2.4376E-05 |
| 12 | 0 | -3.5114E-02 | -4.9822E-03 | -1.4583E-03 | 5.7363E-04 | -1.7545E-05 |
| 13 | 0 | -2.85E-02 | -4.3096E-03 | 1.2786E-03 | 1.7487E-04 | 2.5779E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.0136 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 9.3 | mm | 0.0372 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 25.6 | mm | 0.102 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 4 and 11 are missing in the text of the patent. They were
  found by trying all combinations of signs: only this one gives the printed focal lengths at all
  three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- The table was read by an AI from the text of the patent and traced before it was taken.
