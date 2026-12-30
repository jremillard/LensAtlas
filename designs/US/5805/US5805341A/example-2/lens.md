# Magnifier for a head-mounted display, 35 mm, example 2

- lens: US5805341A/example-2
- source: US5805341A
- example: Example 2 in text.md
- type: head-mounted display
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A display that is worn on the head, by Olympus, with one plastic lens as the magnifier for each eye.
The two eyes see two displays through lenses whose curved pictures fit together where they overlap.
The lens is traced backwards, as in the patent: from the pupil of the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -300 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29.919 | air | pupil of the eye |
| 2 | 18.837 | 12 | 1.51633 | asphere |
| 3 | -348.432 | 23.398 | air |  |
| 4 | infinity |  |  | image |

Materials are the refractive index.

| surface | K | A4 |
|---|---|---|
| 2 | 0 | -2.44773E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | paraxial distance of the display from surface 3 | object at -300 from surface 1 (virtual) | 23.398 | mm | 0.03 | printed | separation of surface 3 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the picture that the eye sees. Traced backwards it is a virtual object: the light
  runs towards a point in front of the eye, so its distance is negative.
- The patent prints a focal length of 31.199 mm; the table gives 35.00 mm. The table is right: with
  it the display is exactly where a picture 300 mm in front of the eye needs it, and 300 mm is
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
