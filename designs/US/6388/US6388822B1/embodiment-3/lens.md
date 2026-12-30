# Two-lens disc objective for 410 nm, NA 0.85

- lens: US6388822B1/embodiment-3
- source: US6388822B1
- example: Table 3 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.349
- numerical_aperture: 0.85
- wavelength_um: 0.41
- reading: AI

## Description

Two lenses with aspheric faces by Sharp for discs with a cover layer of 0.1 mm. This design is for a
blue laser. The invention is about coatings that still work for the steep rays at the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 410 nm, from the glass catalogs.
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
| 1 | 2.24221 | 1.8 | 1.506696 | first lens, asphere |
| 2 | 5.24146 | 1.567663 | air | asphere |
| 3 | 1.08896 | 1.258199 | 1.604487 | second lens, asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | infinity | 0.1 | 1.529569 | cover layer of the disc |
| 6 | infinity | -0.0061882 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.465644 | 2.8765E-03 | 3.50919E-04 | 4.86804E-05 | 8.2864E-06 | 0 | 0 | 0 |
| 2 | 0.623204 | 7.53828E-03 | 1.89304E-03 | 2.28896E-04 | -1.19924E-04 | -1.996E-05 | 1.7419E-05 | -2.01103E-06 |
| 3 | -0.336287 | 4.11775E-03 | 7.31488E-03 | 1.18539E-02 | -2.23074E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.349 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.4955, 1.58913 and 1.51680 with the Abbe numbers 81.6, 61.3 and 64.2 (FCD1,
  BACD5, BK7), as in the first two tables. The text says that this design is for 410 nm; with the
  indices of these glasses at 410 nm (1.50670, 1.60449, 1.52957) the printed focal length and a
  sharp focus come out, with the printed ones they do not.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.054 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
