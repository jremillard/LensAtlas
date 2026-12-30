# Aspheric condenser lens of one element, 26.61 mm, NA 0.908

- lens: US5384659A/table-15
- source: US5384659A
- example: Table 15 (embodiment 4, example 9), in text.md
- type: condenser lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.61
- numerical_aperture: 0.908
- wavelength_um: 0.5461
- reading: AI

## Description

A very strong lens of one piece with two aspheric surfaces, by Mitsubishi. It collects the light of
an arc lamp into a parallel beam for a projector. The half angle of the cone is more than 65
degrees. The table runs from the parallel beam to the lamp. The glass is of the heat-proof
borosilicate kind (n 1.474).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 48.3238.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.95887 | 34.05 | 1.47439 / 66.6 | asphere |
| 2 | -15.14925 | 12.7 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.271027 | 8.96559E-07 | 1.26916E-07 | -4.57773E-10 | 5.103E-13 |
| 2 | -30.603213 | 1.10438E-04 | -3.6217E-07 | 4.87458E-10 | -2.39276E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.61 | mm | 0.02 | printed | Table 15 |
| bf | back focal length |  | 12.7 | mm | 0.03 | printed | Table 15, the last distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A test of the table: the printed focal length comes out exactly, and the whole wide cone meets
  within about 1 mm of the focus.
- The patent also prints WD = 11 mm, the free distance to the lamp. It is shorter than the last
  thickness, because the rim of the lens reaches further back than its middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
