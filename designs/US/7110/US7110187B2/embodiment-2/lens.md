# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.59 to 6.05

- lens: US7110187B2/embodiment-2
- source: US7110187B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.59 to 6.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.59
to 6.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.59 | 24.09 | 3.83 | 1.89 | 1.010557 |
| 2 | 16 | 3.98 | 5.65 | 12.39 | 4.33 | 1.010135 |
| 3 | 29.4 | 6.05 | 1 | 28.26 | 5.26 | 1.010896 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3821.6144 | 1.1 | 1.8061 / 40.73 | element 1 |
| 2 | 7.0024 | 2.5346 | air | asphere |
| 3 | 12.6271 | 2.0798 | 1.92286 / 20.88 | element 2 |
| 4 | 27.4692 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.3331 | 1.9 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -58.2694 | 0.1 | air | asphere |
| 8 | 8.0293 | 3.5504 | 1.6968 / 55.53 | element 4 |
| 9 | -10.5393 | 2 | 1.801 / 34.97 | element 5 |
| 10 | 5.2977 | 1.4479 | air |  |
| 11 | 12.0406 | 2.6 | 1.6968 / 55.53 | element 6 |
| 12 | 73.67 | d12 | air |  |
| 13 | 16.5116 | 2.3 | 1.497 / 81.61 | element 7, asphere |
| 14 | -267.8961 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -1.7277E-04 | -1.061E-06 | -3.5567E-08 | -5.6566E-10 |
| 6 | -14.9562 | 7.9163E-04 | -2.0792E-05 | 6.2009E-07 | -4.832E-09 |
| 7 | -0.1019 | 1.3254E-05 | 5.2361E-06 | -2.4081E-07 | 9.9448E-09 |
| 13 | 0 | -1.2564E-03 | 1.0687E-04 | -4.2596E-06 | 7.8329E-08 |
| 14 | 0 | -1.699E-03 | 1.4652E-04 | -5.8322E-06 | 1.0655E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
