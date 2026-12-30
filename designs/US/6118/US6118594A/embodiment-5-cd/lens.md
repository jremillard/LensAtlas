# Objective with diffractive rings for DVD and CD, CD, 3.53 mm, NA 0.5

- lens: US6118594A/embodiment-5-cd
- source: US6118594A
- example: Embodiment 5 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- half_field_deg: 1
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the rear face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the CD: cover layer 1.2 mm, light of 780 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 780 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 780
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.53.
- Half field: 1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.199 | 1.93 | 1.53677 / 55.6 | element 1, asphere |
| 2 | -9.484 | 1.685 | air | diffractive, asphere |
| 3 | infinity | 1.2 | 1.57346 | cover layer of the disc |
| 4 | infinity | -0.0003007 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.44 | -9.33E-04 | -3.37E-05 | -5.21E-05 | 7.4E-06 | -3.1E-06 |
| 2 | 0 | 1.6E-02 | -2.886E-03 | 1.721E-04 | 2.3E-07 | 0 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 2 | -0.004125732 | 0.000730314 | -4.67532E-05 | 1.420458E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57346.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus over the printed aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
