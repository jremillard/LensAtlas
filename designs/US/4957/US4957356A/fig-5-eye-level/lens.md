# Camera finder held to the eye, with a bright frame (Albada)

- lens: US4957356A/fig-5-eye-level
- source: US4957356A
- example: Numerical Example (FIG. 5), Eye-Level Part
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A simple finder that makes the scene about half as large, like a reversed telescope. A half-silvered
face behind the front lens shows the photographer a bright frame. The light passes the roof prism of
a second finder on the way. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is probably at the d line (587.6 nm). The patent does not say.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The picture is seen with the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.5 | 1.9 | 1.50137 |  |
| 2 | 13.68 | 3 | air |  |
| 3 | 122.42 | 1.8 | 1.50137 |  |
| 4 | 40 | 1.3 | air |  |
| 5 | infinity | 14 | 1.50137 |  |
| 6 | infinity | 0.5 | air |  |
| 7 | infinity | 0.7 | 1.52300 |  |
| 8 | infinity | 4 | air |  |
| 9 | 352.6 | 2.8 | 1.50137 |  |
| 10 | -23.64 | 0 | air |  |

Materials are the index. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| afocal | angle of a ray that enters parallel to the axis at the height 1 mm, after the lens | object far away | 0 | rad | 0.003 | printed | text (7): a finder for the eye |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves as from a point 1097 mm in front of the last surface, about -1 diopter, as usual
  for finders. The angles are 0.519 times as large as without the finder. The patent prints neither
  value.
- The bright frame lies on the front face of the last lens and is seen in the half-silvered surface
  4.
- The table was read by an AI from the text of the patent and traced before it was taken.
