# Projection lens, 4 elements, 35 mm, f/4.8

- lens: US5600488A/embodiment-10
- source: US5600488A
- example: Embodiment 10, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.8
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. One element in front of the stop and
two single ones behind it, then, close to the panel, a large thin plastic lens cut as a Fresnel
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.166 | 1.67 | 1.48749 / 70.2 | element 1 |
| 2 | 80.653 | 1.18 | air |  |
| 3 | infinity | 8.4 | air | stop |
| 4 | -114.415 | 6.37 | 1.60311 / 60.7 | 3 in the patent, element 2 |
| 5 | -14.821 | 3.16 | air | 4 in the patent |
| 6 | -13.111 | 1.82 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | -25.283 | 18.85 | air | 6 in the patent |
| 8 | infinity | 1.82 | 1.49176 / 57.4 | 7 in the patent, element 4 |
| 9 | -18.138 | 10.17639 | air | 8 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | -1 | 3.9071E-08 | -8.3651E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 9 is an aspheric Fresnel surface in the patent: light meets it at its vertex plane and is
  bent as if the surface had the slope of the curve at that height. The curve is given by the radius
  and the aspheric terms.
- The full field is printed as 82.4 degrees for an image 20 times as large as the panel and 82.4
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
