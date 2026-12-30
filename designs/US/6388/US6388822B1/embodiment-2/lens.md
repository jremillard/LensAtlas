# Two-lens disc objective for 635 nm, NA 0.85

- lens: US6388822B1/embodiment-2
- source: US6388822B1
- example: Table 2 in text.md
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

Two lenses with aspheric faces by Sharp for discs with a cover layer of 0.1 mm. The rays meet the
last faces less steeply than in the first design, so that they reflect less. The invention is about
coatings that still work for the steep rays at the edge.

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
| 1 | 2.63323 | 1.8 | 1.4955 | first lens, asphere |
| 2 | 10.60521 | 1.717653 | air | asphere |
| 3 | 1.0998 | 1.334942 | 1.58913 | second lens, asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | infinity | 0.1 | 1.5168 | cover layer of the disc |
| 6 | infinity | -0.0046119 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.52543 | 1.406E-03 | -1.38718E-05 | -4.19149E-05 | -2.35902E-05 | 0 | 0 | 0 |
| 2 | -16.373306 | 3.58574E-03 | 1.25841E-04 | -2.30712E-04 | -1.75007E-04 | -3.6457E-06 | 2.55399E-05 | -4.03278E-06 |
| 3 | -0.340794 | 7.06495E-03 | 3.66307E-03 | 1.79981E-02 | -2.06091E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.349 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the printed indices nd. But 1.4955 with the Abbe number 81.6 is the glass FCD1 at
  635 nm (nd 1.4970).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.012 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
