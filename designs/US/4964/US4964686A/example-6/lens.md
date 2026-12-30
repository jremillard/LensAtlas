# Viewfinder with relay lens

- lens: US4964686A/example-6
- source: US4964686A
- example: Example 6 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder of a camera with a relay lens that turns the picture upright: the eye looks through it
and sees the scene about 0.53 times as large as without it (calculated). The patent's title is
"Finder optical device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 15.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5458.52 | 2.6 | 1.49171 / 57.4 | element 1 |
| 2 | -8.017 | 9.09 | air |  |
| 3 | 8.017 | 2.6 | 1.49171 / 57.4 | element 2 |
| 4 | -5458.52 | 32.72 | air |  |
| 5 | 15.012 | 0.72 | 1.58347 / 30.2 | element 3 |
| 6 | 4.807 | 0.15 | air |  |
| 7 | 4.936 | 2.5 | 1.49171 / 57.4 | element 4 |
| 8 | -11.802 | 27.67 | air |  |
| 9 | 12.135 | 2.4 | 1.49171 / 57.4 | element 5 |
| 10 | infinity | 22.07 | air |  |
| 11 | 389.49 | 1.8 | 1.49171 / 57.4 | element 6 |
| 12 | -19.154 | 0.15 | air |  |
| 13 | 19.154 | 1.8 | 1.49171 / 57.4 | element 7 |
| 14 | -389.49 | 16 | air |  |
| 15 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fp | focal length of surfaces 7 to 8 |  | 7.44 | mm | 0.03 | printed | Example 6 in text.md |
| fn | focal length of surfaces 5 to 6 |  | -12.44 | mm | 0.05 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.05 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.23 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves as in
  the other examples of the patent.
- The text gives no distance of the eye for this example. 16 mm is taken, as printed for example 1.
- The text prints the radius of surface 10 as 0.000. Taken as plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
