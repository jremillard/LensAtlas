# Zoom lens, 7 elements, 5.1 to 14.73 mm, f/2.88 to 5.03

- lens: US7075728B2/example-6
- source: US7075728B2
- example: Example 6, table 19 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.73
- f_number: 2.88 to 5.03
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image-capturing lens and image- capturing
apparatus". It has 7 elements and 5 aspheric surfaces. The focal length is 5.1 to 14.73 mm at f/2.88
to 5.03. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.88 | 13.8 | 3.35 | 1.8 | 0.8043334 |
| 2 | 8.63 | not given | 5.83 | 7.19 | 1.73 | 0.8005488 |
| 3 | 14.73 | 5.03 | 1 | 13.64 | 1.7 | 0.8025844 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.264 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 5.784 | 2.2 | air |  |
| 3 | 33.971 | 1 | 1.497 / 56 | element 2, asphere |
| 4 | 14.45 | 1.8 | 1.607 / 27 | element 3 |
| 5 | -41.485 | d5 | air | asphere |
| 6 | infinity | 0.35 | air | stop |
| 7 | 10.975 | 1.5 | 1.58913 / 61.2 | element 4 |
| 8 | -21.312 | 0.2 | air |  |
| 9 | 4.227 | 2.1 | 1.525 / 56 | element 5, asphere |
| 10 | -20.068 | 0.2 | air |  |
| 11 | -38.713 | 0.9 | 1.607 / 27 | element 6 |
| 12 | 2.889 | d12 | air | asphere |
| 13 | 15.309 | 1.65 | 1.525 / 56 | element 7 |
| 14 | -15.08 | d14 | air | asphere |
| 15 | infinity | 1.15 | 1.5488 / 67 | plate |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.8405 | 1.7291E-04 | -3.1233E-05 | 2.7181E-06 | -2.0058E-08 | -1.5634E-09 |
| 5 | -4.3682 | -3.4001E-04 | -1.8294E-05 | 1.8281E-06 | -3.4433E-08 | -1.2103E-09 |
| 9 | -4.1442 | 6.2368E-03 | -4.3678E-04 | 3.4747E-05 | -1.5268E-06 | 0 |
| 12 | -1.7502 | 9.1889E-03 | 3.6227E-05 | -8.4335E-06 | 2.1996E-06 | 0 |
| 14 | 2.0238 | 2.0346E-04 | -1.7839E-05 | 1.1868E-06 | -4.4798E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Example 6, table 19 in text.md |
| f_2 | focal length | position 2 | 8.63 | mm | 0.0345 | printed | Example 6, table 19 in text.md |
| f_3 | focal length | position 3 | 14.73 | mm | 0.0589 | printed | Example 6, table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not number the stop. It is surface 6 here, and surface 6 of the patent is surface
  7.
- Examples 6 and 7 have the same lens; they differ only in how the indices of the plastics change
  with the temperature.
- The table was read by an AI from the text of the patent and traced before it was taken.
