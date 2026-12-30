# Blue-laser disc objective with a very thin diffractive resin layer, NA 0.85

- lens: US6819491B2/example-2
- source: US6819491B2
- example: Tables 3 and 4 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7613
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens by Sony with a resin layer of 0.01 mm on its front. The layer is a diffraction
grating of the tenth order that corrects the color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices at 405 nm are not in the patent, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 405
  nm, tenth order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.417 | 0.01 | 1.535 | resin layer, diffractive, asphere |
| 2 | 1.417 | 1.51 | 1.837 | objective, LAH53, asphere |
| 3 | 4.093 | 0.74 | air | asphere |
| 4 | infinity | 0.1 | 1.6223 | cover layer of the disc |
| 5 | infinity | -0.0018644 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6324 | 1.267E-02 | -6.013E-04 | 1.023E-03 | -4.741E-04 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.6324 | 1.267E-02 | -6.013E-04 | 1.023E-03 | -4.741E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -16.836 | -7.755E-03 | -5.502E-03 | 3.409E-03 | 2.808E-03 | -1.901E-03 | -2.97E-04 | 3.01E-06 | 2.979E-04 | -8.878E-05 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -0.03527 | -0.001894 | -0.00209 | 0.0003005 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.005 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass (LAH53) but no index. 1.837 for the glass and 1.535 for the resin at
  405 nm were found by tracing: with these the first and the third example are sharp to 0.01 waves.
  Polycarbonate was taken as 1.6223.
- The path terms are ten times the printed ones, because the grating works in the tenth order.
- This example is a little less sharp than the other two with the same indices; 1.8385 for the glass
  would suit it best.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.055 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
