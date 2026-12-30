# Two aspheric lenses that switch a laser printer from 600 to 400 dots per inch in a converging beam

- lens: US5936755A/embodiment-2
- source: US5936755A
- example: construction data of the second embodiment, text.md
- type: beam expander, laser printer
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- magnification: 1.5
- wavelength_um: 0.78
- reading: AI

## Description

A short unit of a convex and a concave aspheric lens by Minolta that swings into the converging beam
of a laser printer. It makes the spots and the spacing of the lines 1.5 times as large and leaves
the focus where it was. So the printer switches from 600 to 400 dots per inch without another
change.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: virtual, 447.38 behind surface 1 (converging light).
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4472 | 4 | 1.51118 | element 1, asphere |
| 2 | infinity | 7.81 | air |  |
| 3 | infinity | 4 | 1.51118 | element 2 |
| 4 | 12.7692 | 431.57 | air | to the point where the beam meets, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.73518E-06 | -1.49996E-08 | -2.11969E-11 | -7.86135E-14 |
| 4 | 0 | -3.44701E-05 | -1.69075E-07 | -4.60179E-10 | -6.71232E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1.5 |  | 0.003 | printed | beam diameter 1.5 times as large, text.md |
| bf | image distance from the last surface |  | 431.57 | mm | 0.5 | printed | the light must meet at the same place as without the unit, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is 447.38 - 4 - 7.81 - 4: the light meets at the same point with and without
  the unit. The table gives 431.63 and a magnification of 1.5002.
- The patent prints the surface parameter epsilon = 1, which is K = 0.
- The heading of the second group of aspheric terms says S1 again. It belongs to S4, as the text
  before it says; with it the focus stays the same from the middle to the edge of the beam.
- Other parts are given by their focal length only: condensing lens 16, cylinder lens 130, scanning
  lens -4000 along and 78 across the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
