# Lens that prints the date on film, 1.08 times

- lens: US5864724A/example-1
- source: US5864724A
- example: Table 1 in text.md
- type: reproduction lens, data printing
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.08
- wavelength_um: 0.5876
- reading: AI

## Description

The optics by Asahi Optical that print the date onto the film while a camera winds it. A row of
light emitting diodes is imaged onto the film by a prism with one curved face and a lens with two
aspheric faces, all of one plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.62 | 1.49176 / 57.4 | cover plate of the light emitting diodes |
| 2 | infinity | 0.7 | air |  |
| 3 | infinity | 6 | 1.49176 / 57.4 | prism, front face |
| 4 | -4.2 | 6.39 | air | prism, back face |
| 5 | 3.349 | 7.08 | 1.49176 / 57.4 | imaging lens, asphere |
| 6 | -10.724 | 4.57 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -3.037E-03 |
| 6 | 0 | -7.757E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -1.08 |  | 0.005 | printed | table 1 |
| image | paraxial image from the last surface | object at the given distance | 4.57 | mm | 0.003 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is the plane of the light emitting diodes, so the object distance is 0.
- The prism turns the path; the file has it straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
