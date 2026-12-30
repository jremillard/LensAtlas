# Projection lens, 5 elements, 35 mm, f/4.8

- lens: US5600488A/embodiment-6
- source: US5600488A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.8
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projector with a liquid crystal panel. One element in front of the stop and
three behind it, then, close to the panel, a large thin plastic lens cut as a Fresnel lens. It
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.606 | 5.63 | 1.65128 / 38.3 | element 1 |
| 2 | 18.409 | 6.02 | air |  |
| 3 | infinity | 3.31 | air | stop |
| 4 | 1474.638 | 5.04 | 1.51633 / 64.1 | 3 in the patent, element 2 |
| 5 | -16.295 | 0.92 | air | 4 in the patent |
| 6 | -36.221 | 2.11 | 1.7552 / 27.5 | 5 in the patent, element 3 |
| 7 | -327.288 | 2.64 | 1.51633 / 64.1 | 6 in the patent, element 4 |
| 8 | -164.551 | 18.03 | air | 7 in the patent |
| 9 | infinity | 2.11 | 1.49176 / 57.4 | 8 in the patent, element 5 |
| 10 | -14.862 | 6.46423 | air | 9 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1 | -3.8647E-06 | 1.5399E-09 | 7.6314E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is an aspheric Fresnel surface in the patent: light meets it at its vertex plane and is
  bent as if the surface had the slope of the curve at that height. The curve is given by the radius
  and the aspheric terms.
- The full field is printed as 82 degrees for an image 20 times as large as the panel and 81.8
  degrees for 4 times. The spaces for these distances are not printed, so the file is for an object
  at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
