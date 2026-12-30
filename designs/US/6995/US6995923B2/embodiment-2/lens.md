# Compact zoom lens, 3 elements, f = 100 to 250 mm, f/2.8 to 4.4

- lens: US6995923B2/embodiment-2
- source: US6995923B2
- example: Embodiment 2
- type: zoom lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 250
- f_number: 2.8 to 4.4
- half_field_deg: 39.7
- wavelength_um: 0.5461
- reading: AI

## Description

A small light zoom lens with 3 elements in three groups for digital cameras and mobile phones, most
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

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 39.7 | 174.1 | 41.68 | 22.44 |
| 2 | 250 | 4.4 | not given | 61.24 | 68.01 | 108.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -688.53 | 26.29 | 1.51 / 56.0 | asphere |
| 2 | 80.63 | d2 | air | asphere |
| 3 | infinity | -0.96 | air | stop |
| 4 | 102.27 | 81.12 | 1.51 / 56.0 | asphere |
| 5 | -112.27 | d5 | air | asphere |
| 6 | 166.5 | 33.03 | 1.51 / 56.0 | asphere |
| 7 | 70.49 | d7 | air | asphere |
| 8 | infinity | 12.83 | 1.51 / 56.0 | glass plate |
| 9 | infinity | 78.179 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.1404E-05 | -1.3366E-08 | 1.5165E-10 | -1.3646E-12 | 0 |
| 2 | 0 | -3.3916E-07 | 2.8369E-07 | 0 | -3.4694E-13 | 0 |
| 4 | 0 | 0 | -2.3561E-07 | 0 | -5.019E-14 | 1.8067E-18 |
| 5 | 0 | 0 | 3.6531E-08 | 0 | 2.1973E-14 | 0 |
| 6 | 0 | -6.3592E-06 | -5.0629E-07 | -1.2806E-10 | 0 | 0 |
| 7 | 0 | -2.727E-05 | -1.1239E-07 | -1.5389E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the zoom positions, Embodiment 2 |
| f_2 | focal length | position 2 | 250 | mm | 1.25 | printed | table of the zoom positions, Embodiment 2 |
| length | distance from the first surface to the image | position 1 | 471.312 | mm | 3 | printed | MTL below the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes with two decimals only. So real rays do not meet well: at F/2.8 the
  light on the axis spreads over about 0.5 mm of the scaled lens. Do not use this lens to test
  sharpness.
- In the wide-angle position the rays of the full field at F/2.8 do not all get through.
- The table was read by an AI from the text of the patent and traced before it was taken.
