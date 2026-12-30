# Viewfinder, 4 elements, 51.33 to 50.07 mm

- lens: US8014074B2/example-7
- source: US8014074B2
- example: Example 7, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.33 to 50.07
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and three aspheric surfaces. The focal length is 51.33
to 50.07 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 14.
- Aperture: 14 mm diameter at the stop.
- Field: object heights up to 12.4.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 51.33 | not given | not given | 2.38 | 2.32 |
| 2 | 52.67 | not given | not given | 0.7 | 4 |
| 3 | 50.07 | not given | not given | 4.1 | 0.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 81.44 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.5 | air |  |
| 6 | -784.851 | 1.75 | 1.78472 / 25.7 | element 1 |
| 7 | 64.053 | d7 | air | asphere |
| 8 | 29.156 | 5 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -33.821 | d9 | air |  |
| 10 | 19.48 | 5.45 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -403.07 | 2.59 | air |  |
| 12 | -39.534 | 2 | 1.49171 / 57.4 | element 4 |
| 13 | 15.023 | 22 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.96037 | -8.33537E-07 | -2.76983E-07 | 3.16395E-09 | -9.94943E-12 |
| 8 | 3.32658 | -2.96857E-05 | -4.47945E-07 | 4.50476E-09 | -1.61645E-11 |
| 10 | 1.13589 | -1.20274E-05 | 1.43817E-07 | -2.31785E-09 | 2.35917E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.33 | mm | 0.05 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 52.67 | mm | 0.05 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 50.07 | mm | 0.05 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.02, -3.01 and 0.99 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 0.97 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
