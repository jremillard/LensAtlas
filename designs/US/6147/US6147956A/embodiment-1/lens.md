# Glass objective with one aspheric face for DVD and CD, NA 0.6, f 1.817 mm

- lens: US6147956A/embodiment-1
- source: US6147956A
- example: Embodiment 1 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8041
- numerical_aperture: 0.592
- wavelength_um: 0.65
- reading: AI

## Description

A single glass lens by Philips with a spherical front. The rear face carries a thin layer of
lacquer, pressed into an aspheric shape. The same lens reads DVDs with parallel light of 650 nm and
CDs with light of 780 nm from a near source. It is little disturbed when the beam is oblique.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.131.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.348 | 0.97 | 1.716 | objective, LaL10 |
| 2 | infinity | 0.005 | 1.56 | lacquer layer |
| 3 | infinity | 0.8797 | air | asphere |
| 4 | infinity | 0.6 | 1.5803 | cover layer of the disc |
| 5 | infinity | 4.8e-06 | air |  |

Materials are the refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.9578088E-02 | 1.467706E-01 | -4.0800287E-02 | 2.8508839E-02 | -8.2745255E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.592 |  | 0.005 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms of the patent belong to heights divided by the largest radius of the face, which is not
  printed. 0.998 mm was found by tracing: only this makes the lens sharp (the patent prints 0.022
  waves), and it also gives the printed focal length. The terms here are for heights in mm.
- A positive term of the patent points to the disc, and so do the terms here. The face has no radius
  of its own, only the r² term.
- The printed focal length (1.817 mm) is that at 780 nm (index 1.7104), where the table gives 1.818
  mm. At 650 nm it is 1.804 mm.
- For CD (780 nm, cover layer 1.2 mm, NA 0.477) the light source is about 20 mm before the lens.
- The index of the polycarbonate disc (1.5803) is not printed.
- The text names the faces the wrong way round in some places ("a spherical concave surface 28").
  Surface 28 is the convex front.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.020 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
