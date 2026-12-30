# Zoom lens, 8 elements, 3.333 to 9.0614 mm, f/2.8 to 5.1198

- lens: US7085072B2/embodiment-11
- source: US7085072B2
- example: Embodiment 11, Numerical Data 11 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 9.0614
- f_number: 2.8 to 5.1198
- half_field_deg: 34.8 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 8 elements and 11 aspheric surfaces. The focal length
is 3.333 to 9.0614 mm at f/2.8 to 5.1198, with a half field of 34.8 to 11.6 degrees. The table gives
3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.8 | 34.8 | 1.13294 | 8.76455 | 1.29551 | 0.5 |
| 2 | 5.7422 | 3.7473 | 18.45 | 3.42982 | 3.08141 | 4.68177 | 0.5 |
| 3 | 9.0614 | 5.1198 | 11.6 | 1.57338 | 0.85 | 8.76961 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.28 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | 0.47 | air |  |
| 4 | 38.81 | 1.2 | 1.762 / 40.1 | element 2, asphere |
| 5 | -20.94 | d5 | air | asphere |
| 6 | -7.08 | 0.85 | 1.4875 / 70.2 | element 3, asphere |
| 7 | 12.24 | 1.18 | 1.7552 / 27.5 | element 4 |
| 8 | 169.86 | d8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.05 | 1.68 | 1.6204 / 60.3 | element 5, asphere |
| 11 | -8.69 | 0.1 | air | asphere |
| 12 | 34 | 1.3 | 1.744 / 44.8 | element 6, asphere |
| 13 | -6.12 | 2.9 | 1.7215 / 29.2 | element 7 |
| 14 | 3.67 | d14 | air | asphere |
| 15 | -73.57 | 3.91 | 1.4875 / 70.2 | element 8, asphere |
| 16 | -3.2 | 0.11 | air | asphere |
| 17 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 18 | infinity | 0.2 | air |  |
| 19 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.5287E-03 | -1.2472E-05 | 5.4883E-07 |
| 4 | 0 | -8.1458E-04 | 2.3177E-05 | 1.6322E-06 |
| 5 | 0 | -4.7517E-04 | 2.2207E-05 | 1.8789E-06 |
| 6 | 0 | 3.1788E-04 | -1.0775E-05 | -5.5304E-08 |
| 8 | 0 | 1.8445E-04 | -1.5848E-05 | 1.3933E-06 |
| 10 | 0 | -4.6799E-04 | -7.1673E-06 | 4.9509E-06 |
| 11 | 0 | 1.6257E-03 | 7.1053E-06 | -8.9714E-06 |
| 12 | 0 | -6.0984E-04 | 6.3349E-05 | -2.5095E-05 |
| 14 | 0 | -4.0945E-04 | 2.3153E-04 | -1.8233E-05 |
| 15 | 0 | -1.8969E-03 | 4.6283E-04 | 2.0204E-06 |
| 16 | 0 | 1.0353E-02 | -2.0638E-04 | 7.729E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 11, Numerical Data 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 11, Numerical Data 11 in text.md |
| f_2 | focal length | position 2 | 5.7422 | mm | 0.023 | printed | Embodiment 11, Numerical Data 11 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 11, Numerical Data 11 in text.md |
| f_3 | focal length | position 3 | 9.0614 | mm | 0.0362 | printed | Embodiment 11, Numerical Data 11 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 11, Numerical Data 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The thickness of surface 15 is printed as 3.01; 3.91 is used: with this one digit all three focal
  lengths fit within 0.2 % and the image distance is the printed 0.50 at all positions; as printed
  the focal lengths are 5.7 % short.
- The table was read by an AI from the text of the patent and traced before it was taken.
