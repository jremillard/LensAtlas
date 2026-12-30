# Compact zoom lens, 4 elements, f = 100 to 200 mm, f/2.8 to 4.4

- lens: US6995923B2/embodiment-4
- source: US6995923B2
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 200
- f_number: 2.8 to 4.4
- half_field_deg: 37.2
- wavelength_um: 0.5461
- reading: AI

## Description

A small light zoom lens with 4 elements in three groups for digital cameras and mobile phones, most
faces aspherical with even and odd terms. The first group stands still, the two others move. All
lengths are scaled to a focal length of 100 mm at the wide-angle end; the real lens is much smaller.
By Fuji Photo Optical, from the patent "Small lightweight zoom lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes 1 - K C² Y² in the root and K = 1 for all faces. That is a sphere, so K is 0
  here.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 37.2 | 92 | 36.61 | 19.71 |
| 2 | 200 | 4.4 | not given | 16.76 | 33.62 | 97.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -778.11 | 29.36 | 1.51 / 56.3 | asphere |
| 2 | 109.1 | 34.67 | air | asphere |
| 3 | 8447.59 | 30.13 | 1.51 / 53.1 | stop |
| 4 | 422.38 | d4 | air |  |
| 5 | infinity | -2.33 | air |  |
| 6 | 84.54 | 69.72 | 1.51 / 56.3 | asphere |
| 7 | -102.78 | d7 | air | asphere |
| 8 | 118.04 | 22.29 | 1.59 / 30.3 | asphere |
| 9 | 60.3 | d9 | air | asphere |
| 10 | infinity | 11.26 | 1.52 / 64.1 | glass plate |
| 11 | infinity | 68.514 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.2263E-05 | -4.6691E-08 | -1.3474E-10 | -1.7243E-12 | 1.2629E-15 | 3.7765E-18 | 3.5878E-21 | 1.3131E-23 |
| 2 | 0 | 9.5603E-06 | 4.5913E-07 | 9.4316E-10 | -4.9806E-13 | 9.3479E-16 | 2.3479E-18 | 7.2134E-22 | 3.253E-24 |
| 6 | 0 | 1.6738E-06 | -3.8285E-07 | 3.0831E-12 | -6.2675E-13 | 3.9022E-21 | 7.3554E-18 | 2.9448E-26 | 3.4362E-26 |
| 7 | 0 | -6.7567E-07 | 7.3144E-08 | -9.2387E-13 | 1.1436E-12 | -4.511E-20 | 2.6337E-19 | -3.2543E-27 | 7.8871E-25 |
| 8 | 0 | 3.4393E-06 | -1.4111E-06 | 2.0023E-11 | 4.0419E-13 | -1.2653E-15 | 5.6849E-19 | 2.7296E-22 | -2.965E-26 |
| 9 | 0 | -8.0165E-06 | -1.3068E-06 | -9.121E-10 | 1.334E-13 | 2.1436E-16 | 9.5775E-19 | -1.0526E-22 | 5.6785E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the zoom positions, Embodiment 4 |
| f_2 | focal length | position 2 | 200 | mm | 1 | printed | table of the zoom positions, Embodiment 4 |
| length | distance from the first surface to the image | position 1 | 411.61 | mm | 3 | printed | MTL below the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes with two decimals only. So real rays do not meet well: at F/2.8 the
  light on the axis spreads over about 0.5 mm of the scaled lens. Do not use this lens to test
  sharpness.
- In the wide-angle position the rays of the full field at F/2.8 do not all get through.
- The table was read by an AI from the text of the patent and traced before it was taken.
