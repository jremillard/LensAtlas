# Relay viewfinder with two diffractive surfaces, three plastic lenses

- lens: US5978145A/embodiment-1
- source: US5978145A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.54607
- reading: AI

## Description

A viewfinder by Minolta for a single-lens reflex camera without a roof prism: it looks at the
focusing screen, a relay lens images the screen once more and turns it upright, and an eyepiece
shows it to the eye. Three plastic lenses are enough because two surfaces carry fine diffractive
grooves that correct the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.07 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ
  in um). A negative C2 focuses.

## System

- Object at a distance of 57.072 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.903 | 1.4914 / 57.82 | element 1, asphere, diffractive |
| 2 | -9.015 | 27.742 | air | asphere |
| 3 | 34.892 | 4.25 | 1.4914 / 57.82 | element 2, asphere |
| 4 | -21.485 | 16 | air |  |
| 5 | 169.332 | 4 | 1.4914 / 57.82 | element 3, asphere, diffractive |
| 6 | -15.655 | 17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.68E-04 | -8.88E-06 | 1.02E-07 | -8.32E-09 |
| 2 | 0.175 | 6.18E-06 | -1.93E-07 | -4.16E-08 | -3.28E-10 |
| 3 | 0.151 | -2.5E-05 | -4.52E-07 | 1E-09 | 0 |
| 5 | -9530 | -6.21E-05 | -1.48E-07 | 7.42E-09 | -6.31E-11 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -0.00218 | 1.36e-06 | 4.72e-07 | -3.3e-08 |
| 5 | -0.0011 | -1.68e-05 | 3.76e-07 | -2.2e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 1 to 2 |  | 17.21 | mm | 0.17 | printed | Embodiment 1 and table with phi_Rt in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the object plane at 57.072 mm: the light leaves with -1.38 diopters. The picture
  stands upright for the eye, since it is turned over once more behind the objective of the camera.
- The expected focal length is the inverse of the printed power of the relay lens, glass and grooves
  together. It is printed for the green e line, for which the grooves are designed; the indices are
  for the d line.
- The patent also prints the power 0.0469 (1/mm) for the third group. The table gives 0.0361, the
  grooves alone 0.00220 as printed. The light leaves nearly parallel with the table as it stands, so
  the table is right.
- The design wavelength of the grooves is 0.54607 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
