# Projection lens, 5 elements, 35 mm, f/4.8

- lens: US5600488A/embodiment-5
- source: US5600488A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.8
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. Two elements in front of the stop and
a cemented pair behind it, then, close to the panel, a large thin plastic lens cut as a Fresnel
lens. It collects the light of the whole panel into the small lenses, so these stay small and cheap.
For focusing at another distance the lens group and the Fresnel lens move separately.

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
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.939 | 2.67 | 1.51633 / 64.1 | element 1 |
| 2 | 9.652 | 1.32 | air |  |
| 3 | 21.08 | 1.16 | 1.58913 / 61.2 | element 2 |
| 4 | 31.527 | 0.88 | air |  |
| 5 | infinity | 7.1 | air | stop |
| 6 | 311.182 | 7.57 | 1.58913 / 61.2 | 5 in the patent, element 3 |
| 7 | -17.465 | 1.16 | 1.78472 / 25.7 | 6 in the patent, element 4 |
| 8 | -36.83 | 20.49 | air | 7 in the patent |
| 9 | 167.478 | 1.94 | 1.49176 / 57.4 | 8 in the patent, element 5, Fresnel surface, asphere |
| 10 | -18.779 | 9.218274 | air | 9 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | -1 | -2.0896E-07 | -5.4739E-10 |
| 10 | -1 | -1.9932E-06 | -3.4538E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 9 and 10 are aspheric Fresnel surfaces in the patent: light meets it at its vertex plane
  and is bent as if the surface had the slope of the curve at that height. The curve is given by the
  radius and the aspheric terms.
- The full field is printed as 83.6 degrees for an image 20 times as large as the panel and 83.4
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
