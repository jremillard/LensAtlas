# Tilted magnifier for a head-mounted display, 31 mm, example 3

- lens: US5805341A/example-3
- source: US5805341A
- example: Example 3 in text.md
- type: head-mounted display
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A display that is worn on the head, by Olympus. A thin negative lens before the eye sets the
distance of the picture; a tilted positive lens behind it magnifies the tilted display. The two
eyes see two displays through lenses whose curved pictures fit together where they overlap. The
lens is traced backwards, as in the patent: from the pupil of the eye to the display.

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

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | stop, pupil of the eye |
| 2 | even asphere | -19.615 | 5 | 1.51633 | surface 2 of the patent |
| 3 | even asphere | -22.16 | 2 | air | surface 3 of the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 31.803 | 8 | 1.51633 | surface 4 of the patent |
| 6 | even asphere | -33.165 | 30.136 | air | surface 5 of the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity |  |  | image, the display |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 9.866910E-05 | 0.000000E+00 |
| 3 | 0 | 6.846200E-05 | 0.000000E+00 |
| 5 | 0 | 9.754510E-06 | 4.947020E-08 |
| 6 | 0 | 2.437050E-05 | 8.787420E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.387 | 15 | 0 | 0 | decenter first |
| 7 | 0 | 3.107 | -5.41 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | all surfaces centered, without the coordinate breaks | 31 | mm | 0.005 | printed | f of the example, text.md |
| petzval_times_f | Petzval sum times focal length | all surfaces centered | 0.588 |  | 0.001 | printed | PS.f of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the picture for this example. The table gives about 1 m.
- Proof of the signs of the tilts: the light along the axis of the eye meets the middle of the
  display within 0.01 mm.
- Check: rays through a pupil of 4 mm were traced to the display in the plane of the drawing. They
  meet within 0.12 mm for all angles that pass the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
