# Projection lens, 7 elements, 35 mm, f/4

- lens: US5600488A/embodiment-2
- source: US5600488A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.0
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. Three elements in front of the stop
and three behind it, then, close to the panel, a large thin plastic lens cut as a Fresnel lens. It
collects the light of the whole panel into the small lenses, so these stay small and cheap. For
focusing at another distance the lens group and the Fresnel lens move separately.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.06 | 3.28 | 1.58913 / 61.2 | element 1 |
| 2 | 19.328 | 1.16 | 1.60342 / 38 | element 2 |
| 3 | 9.963 | 0.68 | air |  |
| 4 | 19.338 | 1.62 | 1.58913 / 61.2 | element 3 |
| 5 | 45.022 | 0.48 | air |  |
| 6 | infinity | 3.15 | air | stop |
| 7 | -172.86 | 6.9 | 1.53172 / 48.9 | 6 in the patent, element 4 |
| 8 | -14.169 | 1.45 | 1.78472 / 25.7 | 7 in the patent, element 5 |
| 9 | -73.544 | 0.48 | air | 8 in the patent |
| 10 | -1277.17 | 6.05 | 1.51633 / 64.1 | 9 in the patent, element 6 |
| 11 | -31.768 | 16.36 | air | 10 in the patent |
| 12 | infinity | 1.93 | 1.49176 / 57.4 | 11 in the patent, element 7 |
| 13 | -16.909 | 9.870037 | air | 12 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1 | -3.5023E-07 | 8.9364E-11 | 2.1011E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is an aspheric Fresnel surface in the patent: light meets it at its vertex plane and is
  bent as if the surface had the slope of the curve at that height. The curve is given by the radius
  and the aspheric terms.
- The full field is printed as 82.6 degrees for an image 20 times as large as the panel and 82.4
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
