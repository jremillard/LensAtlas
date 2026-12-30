# Viewfinder, 4 elements, 51.33 to 50.22 mm

- lens: US8014074B2/example-4
- source: US8014074B2
- example: Example 4, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.33 to 50.22
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and three aspheric surfaces. The focal length is 51.33
to 50.22 mm. The table gives 3 positions.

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
| 1 | 51.33 | not given | not given | 2.48 | 2.32 |
| 2 | 52.51 | not given | not given | 0.7 | 4.1 |
| 3 | 50.22 | not given | not given | 4.3 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 81.44 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.5 | air |  |
| 6 | -784.851 | 1.89 | 1.78472 / 25.7 | element 1 |
| 7 | 68.609 | d7 | air | asphere |
| 8 | 28.846 | 5 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -35.502 | d9 | air |  |
| 10 | 19.087 | 5.46 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -276.864 | 2.34 | air |  |
| 12 | -52.358 | 2 | 1.57099 / 50.8 | element 4 |
| 13 | 15.896 | 22 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.36836 | -3.06435E-06 | -2.36442E-07 | 3.31369E-09 | -1.11895E-11 |
| 8 | 3.57007 | -3.06375E-05 | -4.74601E-07 | 5.44906E-09 | -2.15842E-11 |
| 10 | 1.04379 | -1.83099E-05 | 1.89658E-07 | -3.45695E-09 | 5.85322E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.33 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 52.51 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 50.22 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.02, -3.01 and 0.98 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 0.97 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
