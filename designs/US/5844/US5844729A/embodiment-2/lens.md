# Wide-angle lens, 11 elements, 100 mm, f/3.5

- lens: US5844729A/embodiment-2
- source: US5844729A
- example: Embodiment 2 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide angle photographic lens". It has 11
elements and 1 aspheric surface. The focal length is 100 mm at f/3.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 902.61 | 11.76 | 1.694 / 56.3 | element 1 |
| 2 | 62.22 | 60.14 | air | asphere |
| 3 | 212.63 | 111.12 | 1.6727 / 32.2 | element 2 |
| 4 | -187.6 | 6.53 | 1.80218 / 44.7 | element 3 |
| 5 | 42.56 | 42.49 | 1.86994 / 39.8 | element 4 |
| 6 | 464.02 | 0.65 | air |  |
| 7 | 117.6 | 29.41 | 1.51823 / 58.9 | element 5 |
| 8 | -56.03 | 11.11 | 1.76684 / 46.8 | element 6 |
| 9 | -189.13 | 5.23 | air |  |
| 10 | infinity | 20.92 | air | stop |
| 11 | -273.21 | 25.82 | 1.56384 / 60.7 | element 7 |
| 12 | -46.45 | 12.42 | 1.80454 / 39.8 | element 8 |
| 13 | -93.09 | 0.65 | air |  |
| 14 | -172.81 | 21.56 | 1.86994 / 39.8 | element 9 |
| 15 | 204.97 | 35.94 | 1.48749 / 70.4 | element 10 |
| 16 | -104.29 | 0.65 | air |  |
| 17 | 5450 | 24.84 | 1.62041 / 60.1 | element 11 |
| 18 | -187.93 | 246.9 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.95 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 246.9 | mm | 0.6 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives kappa = 0.05 for surface 2 in a formula with 1 - kappa c² y². The constant K of
  the table below is kappa - 1.
- The table prints 1.80454 / 39.8 for lens 8; tables 1 and 3 have 1.86994 / 39.8 at this place. As
  printed the focal length and the image distance follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
