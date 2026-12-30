# Viewfinder, 4 elements, 52.09 to 50.35 mm

- lens: US8014074B2/example-3
- source: US8014074B2
- example: Example 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.09 to 50.35
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and three aspheric surfaces. The focal length is 52.09
to 50.35 mm. The table gives 3 positions.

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
| 1 | 52.09 | not given | not given | 2.37 | 2.25 |
| 2 | 54.02 | not given | not given | 0.7 | 4 |
| 3 | 50.35 | not given | not given | 4.01 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 82.84 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.5 | air |  |
| 6 | infinity | 1.75 | 1.58306 / 30.2 | element 1 |
| 7 | 44.429 | d7 | air | asphere |
| 8 | 28.931 | 4.5 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -47.741 | d9 | air |  |
| 10 | 19.186 | 5.37 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -122.201 | 3.02 | air |  |
| 12 | -314.833 | 2.15 | 1.64769 / 33.8 | element 4 |
| 13 | 15.281 | 22 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 4.46726 | -1.0147E-05 | 2.02087E-09 | -2.74473E-10 | 2.55254E-13 |
| 8 | -10.3105 | 3.28785E-05 | -1.86356E-07 | 5.74535E-10 | -1.52724E-12 |
| 10 | -0.502569 | 1.16932E-05 | -1.38784E-08 | 5.27327E-11 | 1.05579E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.09 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 54.02 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 50.35 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.01, -3.00 and 1.00 dioptres
  in the three positions. The patent prints -1.0, -3.0 and +1.0.
- The patent prints an observation magnification of 0.96 at -1 dioptre.
- The plane plates in front of element 1 (surfaces 2 and 4) are the cover of the focusing screen and
  the roof prism, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
