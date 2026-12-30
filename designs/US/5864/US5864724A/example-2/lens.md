# Lens that prints the date on film, 0.75 times

- lens: US5864724A/example-2
- source: US5864724A
- example: Table 2 in text.md
- type: reproduction lens, data printing
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.75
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
| 4 | -4.2 | 8.24 | air | prism, back face |
| 5 | 3.792 | 5.35 | 1.49176 / 57.4 | imaging lens, asphere |
| 6 | -4.561 | 4.45 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -3.241E-03 |
| 6 | 0 | -6.668E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.75 |  | 0.005 | printed | table 2 |
| image | paraxial image from the last surface | object at the given distance | 4.45 | mm | 0.003 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is the plane of the light emitting diodes, so the object distance is 0.
- The prism turns the path; the file has it straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
