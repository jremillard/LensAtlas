# Two-lens disc objective for 635 nm, NA 0.85

- lens: US6388822B1/embodiment-1
- source: US6388822B1
- example: Table 1 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.349
- numerical_aperture: 0.85
- wavelength_um: 0.635
- reading: AI

## Description

Two lenses with aspheric faces by Sharp for discs with a cover layer of 0.1 mm. The invention is
about coatings that still work for the steep rays at the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Indices as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.9933.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.29957 | 1.8 | 1.4955 | first lens, asphere |
| 2 | 9.13242 | 1.512127 | air | asphere |
| 3 | 1.11556 | 1.2 | 1.58913 | second lens, asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | infinity | 0.1 | 1.5168 | cover layer of the disc |
| 6 | infinity | -0.0058249 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.546649 | 6.77362E-04 | -5.33334E-06 | -5.3152E-05 | -4.3121E-06 | 0 | 0 | 0 |
| 2 | -32.356495 | 2.50189E-03 | 2.76494E-04 | -4.48344E-05 | -1.27558E-04 | 3.28618E-07 | 2.43094E-05 | -4.51777E-06 |
| 3 | -0.317089 | -6.26846E-03 | 6.27622E-03 | 7.69126E-03 | -1.50332E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.349 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the printed indices nd. But 1.4955 with the Abbe number 81.6 is the glass FCD1 at
  635 nm (nd 1.4970).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
