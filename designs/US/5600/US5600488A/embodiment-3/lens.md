# Projection lens, 6 elements, 35 mm, f/4

- lens: US5600488A/embodiment-3
- source: US5600488A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.0
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. Three elements in front of the stop
and a cemented pair behind it, then, close to the panel, a large thin plastic lens cut as a Fresnel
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.319 | 4.28 | 1.51633 / 64.1 | element 1 |
| 2 | 144.693 | 0.95 | 1.54072 / 47.2 | element 2 |
| 3 | 12.51 | 0.98 | air |  |
| 4 | 26.272 | 1.44 | 1.762 / 40.1 | element 3 |
| 5 | 52.29 | 0.66 | air |  |
| 6 | infinity | 6.42 | air | stop |
| 7 | -214.623 | 10.46 | 1.58913 / 61.2 | 6 in the patent, element 4 |
| 8 | -15.401 | 1.14 | 1.84666 / 23.8 | 7 in the patent, element 5 |
| 9 | -25.719 | 18.21 | air | 8 in the patent |
| 10 | -179.588 | 1.9 | 1.49176 / 57.4 | 9 in the patent, element 6, asphere |
| 11 | -16.786 | 7.543344 | air | 10 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1 | 5.89E-07 | -3.7444E-10 |
| 11 | -1 | 2.3236E-07 | -1.2297E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11 is an aspheric Fresnel surface in the patent: light meets it at its vertex plane and is
  bent as if the surface had the slope of the curve at that height. The curve is given by the radius
  and the aspheric terms.
- The full field is printed as 83 degrees for an image 20 times as large as the panel and 82.8
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
