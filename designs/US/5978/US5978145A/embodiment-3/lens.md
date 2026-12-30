# Relay viewfinder with two diffractive surfaces, three plastic lenses

- lens: US5978145A/embodiment-3
- source: US5978145A
- example: Embodiment 3 in text.md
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

- Object at a distance of 38.816 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.496 | 3 | 1.4914 / 57.82 | element 1, asphere |
| 2 | -27.623 | 3.321 | air |  |
| 3 | 17.074 | 5.5 | 1.4914 / 57.82 | element 2, asphere |
| 4 | -9.476 | 33.946 | air | asphere, diffractive |
| 5 | 22.538 | 5.5 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -16.262 | 18 | air | asphere, diffractive |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.98 | -9.52E-05 | -2.13E-05 | 2.12E-06 | -1.57E-07 |
| 3 | -11.3 | -1.51E-05 | -5.7E-07 | -1.6E-08 | 1.29E-10 |
| 4 | -0.145 | 4.42E-05 | 6.83E-07 | 1.1E-09 | -9.39E-11 |
| 5 | -6.54 | -1.17E-05 | -4.89E-07 | -8.88E-09 | -1.62E-10 |
| 6 | 0.0598 | -2.42E-06 | -1.14E-07 | -4E-09 | 4.28E-13 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -0.00228 | 3.52e-07 | -7.86e-08 | -2.98e-09 |
| 6 | -0.00165 | 8.18e-06 | 3.9e-08 | -6.73e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 1 to 4 |  | 12.74 | mm | 0.13 | printed | Embodiment 3 and table with phi_Rt in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the object plane at 38.816 mm: the light leaves with -1.45 diopters. The picture
  stands upright for the eye, since it is turned over once more behind the objective of the camera.
- The expected focal length is the inverse of the printed power of the relay lens, glass and grooves
  together. It is printed for the green e line, for which the grooves are designed; the indices are
  for the d line.
- The patent prints A4 of surface 1 as -9.52 x 10^-1. No ray off the axis could pass such a surface.
  With 10^-5 the light of the axis point leaves the eyepiece in parallel over most of the pupil;
  with 10^-3 and 10^-4 it does not, and 10^-6 is only slightly worse. Read as -9.52 x 10^-5.
- The design wavelength of the grooves is 0.54607 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
