# Viewfinder, 4 elements, 49.88 to 48.97 mm

- lens: US8014074B2/example-9
- source: US8014074B2
- example: Example 9, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.88 to 48.97
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and three aspheric surfaces. The focal length is 49.88
to 48.97 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 14.
- Aperture: 10 mm diameter at the stop.
- Field: object heights up to 13.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 49.88 | not given | not given | 2.58 | 2.21 |
| 2 | 50.46 | not given | not given | 0.7 | 4.6 |
| 3 | 48.97 | not given | not given | 4.49 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 82.5 | 1.7725 / 49.6 |  |
| 5 | infinity | 2.27 | air |  |
| 6 | infinity | 1.5 | 1.78472 / 25.7 | element 1 |
| 7 | 64.053 | d7 | air | asphere |
| 8 | 27.444 | 5.68 | 1.56 / 56.2 | element 2, asphere |
| 9 | -37.018 | d9 | air |  |
| 10 | 19.48 | 5.59 | 1.5247 / 56.2 | element 3, asphere |
| 11 | 105.925 | 0.82 | air |  |
| 12 | -4622.353 | 1.85 | 1.57501 / 41.5 | element 4 |
| 13 | 15.224 | 22 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.96037 | -8.33537E-07 | -2.76983E-07 | 3.16395E-09 | -9.94943E-12 |
| 8 | 2.49502 | -3.26642E-05 | -4.0954E-07 | 4.05312E-09 | -1.39299E-11 |
| 10 | 1.13589 | -1.20274E-05 | 1.43817E-07 | -2.31785E-09 | 2.35917E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.88 | mm | 0.05 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 50.46 | mm | 0.05 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 48.97 | mm | 0.05 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -0.99, -2.99 and 1.00 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 1.00 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
