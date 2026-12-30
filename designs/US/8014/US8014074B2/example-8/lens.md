# Viewfinder, 4 elements, 45.48 to 44.47 mm

- lens: US8014074B2/example-8
- source: US8014074B2
- example: Example 8, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 45.48 to 44.47
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and one aspheric surface. The focal length is 45.48 to
44.47 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 14.
- Aperture: 12 mm diameter at the stop.
- Field: object heights up to 13.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 45.48 | not given | not given | 2.38 | 1.12 |
| 2 | 46.47 | not given | not given | 0.7 | 3.31 |
| 3 | 44.47 | not given | not given | 3.76 | 0.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 93.35 | 1.65844 / 50.9 |  |
| 5 | infinity | 0.49 | air |  |
| 6 | infinity | 1.47 | 1.84666 / 23.8 | element 1 |
| 7 | 72.678 | d7 | air |  |
| 8 | 30.704 | 5.6 | 1.6516 / 58.5 | element 2, asphere |
| 9 | -73.148 | d9 | air |  |
| 10 | 19.522 | 6.02 | 1.7725 / 49.6 | element 3 |
| 11 | 254.087 | 3.73 | air |  |
| 12 | -89.011 | 1.69 | 1.72825 / 28.5 | element 4 |
| 13 | 13.364 | 22 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.969483 | -1.06144E-05 | -8.90915E-09 | 7.87746E-12 | -9.02678E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.48 | mm | 0.05 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 46.47 | mm | 0.05 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 44.47 | mm | 0.05 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -0.98, -3.30 and 1.00 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 1.10 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
