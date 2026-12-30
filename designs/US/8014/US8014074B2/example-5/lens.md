# Viewfinder, 5 elements, 52.43 to 50.7 mm

- lens: US8014074B2/example-5
- source: US8014074B2
- example: Example 5, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.43 to 50.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 5 elements and three aspheric surfaces. The focal length is 52.43
to 50.7 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 16.
- Aperture: 10 mm diameter at the stop.
- Field: object heights up to 13.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 52.43 | not given | not given | 2.44 | 2.28 |
| 2 | 54.51 | not given | not given | 0.7 | 4 |
| 3 | 50.7 | not given | not given | 4.04 | 0.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 84.53 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.9 | air |  |
| 6 | -155.465 | 1.75 | 1.58306 / 30.2 | element 1 |
| 7 | 53.653 | d7 | air | asphere |
| 8 | 27.744 | 4.94 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -38.038 | d9 | air |  |
| 10 | 24.368 | 5.7 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -60.857 | 1.64 | air |  |
| 12 | -97.437 | 1.82 | 1.58306 / 30.2 | element 4 |
| 13 | 60 | 1.73 | air |  |
| 14 | infinity | 2.5 | 1.49171 / 57.4 | element 5 |
| 15 | 16.782 | 22 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.22533 | 8.19944E-07 | -2.20569E-07 | 1.71777E-10 | 2.06967E-12 |
| 8 | 0.912674 | -1.62878E-05 | -2.56717E-07 | -2.36385E-10 | 3.61096E-12 |
| 10 | 1.3849 | -1.32981E-05 | 2.0145E-08 | 1.54281E-09 | -8.54007E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.43 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 54.51 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 50.7 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.01, -3.26 and 1.10 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 0.96 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
