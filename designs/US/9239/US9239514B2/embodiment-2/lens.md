# Camera lens for stereo pictures, 4 elements, 10.5 mm, f/2.8

- lens: US9239514B2/embodiment-2
- source: US9239514B2
- example: Embodiment 2, Tables 3 and 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.8
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for stereo pictures with one lens. Two polarizers beside each other at the
stop divide the pupil into a left and a right half.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.801 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1500 | 0.6 | 1.53 / 55.8 | element 1 |
| 2 | 4.682 | 3.207 | air | asphere |
| 3 | infinity | 0.3 | 1.52 / 64.2 | polarizer plate |
| 4 | infinity | 1.602 | air |  |
| 5 | 7.876 | 1.993 | 1.53 / 55.8 | element 2, asphere |
| 6 | -6.82 | 3.151 | air | asphere |
| 7 | -17.833 | 0.6 | 1.64 / 24.0 | element 3, asphere |
| 8 | 8.627 | 0.989 | air | asphere |
| 9 | 79.991 | 1.106 | 1.53 / 55.8 | element 4, asphere |
| 10 | -6.243 | 7 | air | asphere |
| 11 | infinity | 0.5 | 1.52 / 64.2 | cover glass plate |
| 12 | infinity | 5.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.071 | -1.36E-04 | 5.72E-06 | -7.61E-07 | 4.75E-08 |
| 5 | -1 | -4.47E-04 | -5.6E-06 | -6.02E-07 | 2.56E-08 |
| 6 | -1 | 1.96E-04 | -1.76E-05 | -2.459E-07 | 1.92E-08 |
| 7 | -1 | 4.33E-04 | -3E-06 | -2.86E-07 | 1.92E-07 |
| 8 | 0.0325 | -1.37E-04 | 9.19E-06 | 6.54E-07 | 4.41E-08 |
| 9 | -1 | -1.67E-04 | -1.64E-06 | 1.35E-06 | -4.62E-08 |
| 10 | -0.77 | 3.78E-05 | 2.48E-06 | -1.12E-07 | 5.5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.19 | printed | lens table of Embodiment 2, Tables 3 and 4 in text.md |
| im | paraxial image distance from the last surface |  | 5.453 | mm | 0.12 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- D of surface 6 is printed as 0192E-07 and read as 0.192E-07.
- The focal length of the table is 10.65 mm, the patent prints 10.5 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
