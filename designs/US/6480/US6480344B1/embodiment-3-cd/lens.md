# Objective with diffractive rings for DVD and CD, CD, 3.47 mm, NA 0.46

- lens: US6480344B1/embodiment-3-cd
- source: US6480344B1
- example: Embodiment 3 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- numerical_aperture: 0.46
- wavelength_um: 0.787
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the CD: cover layer 1.2 mm, light of 787 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 787 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 787 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.1924.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.162 | 2.4 | 1.53665 | element 1, diffractive, asphere |
| 2 | -7.999 | 1.373 | air | asphere |
| 3 | infinity | 1.2 | 1.57326 | cover layer of the disc |
| 4 | infinity | -0.000284 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.44 | -2.655E-03 | -2.351E-04 | -8.099E-05 | 1.595E-05 | -4.538E-06 |
| 2 | 0 | 1.527E-02 | -2.743E-03 | 7.932E-06 | 2.556E-05 | 0 |

Diffractive terms, in mm of light path at 0.787 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 0.000787 | -0.001159408 | -0.0001029553 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57326, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the printed aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
