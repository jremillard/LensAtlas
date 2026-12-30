# Aspheric beam shaper, laser beam to even light, 364 nm

- lens: US5642209A/beam-shaper
- source: US5642209A
- example: Data for elements 8 and 9, 363.789 nm, in text.md
- type: laser beam shaper
- elements: 2
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.363789
- reading: AI

## Description

Two aspheric lenses of calcium fluoride that turn a laser beam with a bright middle into a beam of
even brightness. The first lens spreads the middle of the beam more than its edge, the second makes
the light parallel again. It feeds the projector that writes a honeycomb pattern into eyeglass
lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is that at 363.789 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 54.
- Field: not given in the text.
- No image: the light leaves as a parallel beam.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | 1.445016 | element 8 |
| 2 | 105.65122 | 500 | air | asphere |
| 3 | 333.54885 | 15 | 1.445016 | element 9, asphere |
| 4 | infinity | -45646.58 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.78848 | -4.61753E-06 | 2.00366E-09 |
| 3 | -0.73469 | 4.5014E-08 | -8.18844E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| edge_height | height of the edge ray behind element 9 | ray enters 27 mm from the axis | 40 | mm | 2 | printed | radii of the working apertures, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Ray trace: the light leaves nearly parallel, within 0.007 rad. A ray that enters 5 mm from the
  axis leaves at 15.0 mm, one at 27 mm leaves at 41.8 mm. So the middle is spread three times, the
  edge much less.
- For 441.567 nm the distance between the lenses is 502.976 mm and the index 1.439141.
- The table was read by an AI from the text of the patent and traced before it was taken.
