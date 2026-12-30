# Shifted magnifier for a head-mounted display, 25 mm, example 4

- lens: US5805341A/example-4
- source: US5805341A
- example: Example 4 in text.md
- type: head-mounted display
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A display that is worn on the head, by Olympus. A weak negative lens before the eye is shifted by
5 mm against the positive lens and the display behind it. The two eyes see two displays through
lenses whose curved pictures fit together where they overlap. The lens is traced backwards, as in
the patent: from the pupil of the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis.
- Refractive index is at the d line (587.6 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent counts its angles counterclockwise in the yz plane, from +z towards +y. The tilts here
  have the opposite sign.

## System

- Object at a distance of -262 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11.56 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -59.018 | 5 | 1.51633 | surface 2 of the patent |
| 4 | sphere | -98.095 | 2 | air | surface 3 of the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | 19.742 | 7 | 1.51633 | surface 4 of the patent |
| 7 | sphere | -29.418 | 20.765 | air | surface 5 of the patent |
| 8 | sphere | infinity |  |  | image, the display |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -4.096200E-05 | 0.000000E+00 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 5 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | all surfaces centered, without the coordinate breaks | 25 | mm | 0.005 | printed | f of the example, text.md |
| petzval_times_f | Petzval sum times focal length | all surfaces centered | 0.663 |  | 0.001 | printed | PS.f of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the picture for this example. The table gives about
  260 mm.
- The shift of -5 mm of surface 2 and that of +5 mm of surface 4 cancel each other: the positive
  lens and the display are on the axis of the pupil.
- Check: rays through a pupil of 4 mm were traced to the display in the plane of the drawing. They
  meet within 0.07 mm for all angles that pass the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
