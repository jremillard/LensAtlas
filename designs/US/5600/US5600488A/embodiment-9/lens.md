# Projection lens, 4 elements, 35 mm, f/4.8

- lens: US5600488A/embodiment-9
- source: US5600488A
- example: Embodiment 9, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.8
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. One aspheric plastic element in front
of the stop and a cemented pair behind it, then, close to the panel, a large thin plastic lens cut
as a Fresnel lens. It collects the light of the whole panel into the small lenses, so these stay
small and cheap. For focusing at another distance the lens group and the Fresnel lens move
separately.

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
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.413 | 5.77 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 18.009 | 4.48 | air |  |
| 3 | infinity | 6.57 | air | stop |
| 4 | 103.396 | 5.86 | 1.58913 / 61.2 | 3 in the patent, element 2 |
| 5 | -30.968 | 1.16 | 1.78472 / 25.7 | 4 in the patent, element 3 |
| 6 | -99.201 | 14.98 | air | 5 in the patent |
| 7 | 97.77 | 4.36 | 1.49176 / 57.4 | 6 in the patent, element 4, asphere |
| 8 | -17.824 | 10.76149 | air | 7 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 8.791E-06 | 6.1388E-08 |
| 7 | 0 | -2.4261E-06 | 0 |
| 8 | -1 | -1.5008E-06 | -4.684E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 8 is an aspheric Fresnel surface in the patent: light meets it at its vertex plane and is
  bent as if the surface had the slope of the curve at that height. The curve is given by the radius
  and the aspheric terms.
- The full field is printed as 81 degrees for an image 20 times as large as the panel and 81.4
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
