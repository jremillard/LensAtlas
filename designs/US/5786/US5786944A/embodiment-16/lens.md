# Zoom lens for a compact camera, 9 elements, 82 to 234 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-16
- source: US5786944A
- example: Sixteenth Embodiment, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 234
- f_number: 4.6 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A long zoom lens by Minolta for a camera without a mirror on 35 mm film. 9 elements, 3 aspheric
surfaces. The groups have positive, positive and negative power.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 82 | 4.6 | 11.762 | 9.447 | 31.105 |
| 2 | 138 | 5.2 | 36.109 | 5.015 | 46.9083 |
| 3 | 234 | 5.7 | 42.55 | 1 | 90.5001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.564 | 8.85 | 1.67339 / 29.25 | element 1 |
| 2 | 421.058 | 0.1 | air |  |
| 3 | 34.256 | 8.48 | 1.48749 / 70.44 | element 2 |
| 4 | -488.749 | 1.3 | 1.80518 / 25.43 | element 3 |
| 5 | 29.724 | d5 | air |  |
| 6 | -38.801 | 2.45 | 1.77551 / 37.90 | element 4, asphere |
| 7 | 42.307 | 1.32 | air |  |
| 8 | infinity | 1.48 | air | stop |
| 9 | -274.307 | 5.25 | 1.51680 / 64.20 | element 5 |
| 10 | -16.525 | 0.9 | air |  |
| 11 | 48.36 | 5.13 | 1.48749 / 70.44 | element 6 |
| 12 | -20.656 | d12 | air |  |
| 13 | -820.647 | 0.8 | 1.83400 / 37.05 | element 7, asphere |
| 14 | 19.756 | 2.55 | air |  |
| 15 | -55.324 | 0.8 | 1.85000 / 40.04 | element 8 |
| 16 | 35.028 | 0.23 | air | asphere |
| 17 | 105.734 | 2.93 | 1.79850 / 22.60 | element 9 |
| 18 | -24.386 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.5731E-05 | -3.1441E-07 | 4.9324E-09 | -6.0268E-11 | 2.7929E-13 |
| 13 | 0 | -1.2079E-04 | 6.6521E-07 | -7.8435E-09 | 8.4146E-11 | -4.4119E-13 |
| 16 | 0 | -1.3246E-04 | 7.3791E-07 | -9.4943E-09 | 8.6587E-11 | -4.4144E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Sixteenth Embodiment in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Sixteenth Embodiment in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Sixteenth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 5.615 for the space behind surface 12 at the middle position. It is 5.015: then
  the focal length is 138.1 mm (printed 138.0; it would be 129.4 with 5.615).
- The sum of all spaces is printed as 83.791 and 86.21 mm for the middle and long positions. The
  numbers here add up to 83.694 and 86.12. So d5 may be 0.09 larger there. The focal lengths do not
  depend on it much.
- The patent does not print the distance of the image. The last thickness is calculated: 31.105,
  46.908, 90.500 mm at the 3 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
