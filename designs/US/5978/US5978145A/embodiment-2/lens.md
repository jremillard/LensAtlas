# Relay viewfinder with two diffractive surfaces, three plastic lenses

- lens: US5978145A/embodiment-2
- source: US5978145A
- example: Embodiment 2 in text.md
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in
  um). A negative C2 focuses.

## System

- Object at a distance of 51.177 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.4914 / 57.82 | element 1, asphere |
| 2 | -7.929 | 26.629 | air | asphere, diffractive |
| 3 | -91.927 | 4 | 1.4914 / 57.82 | element 2, asphere, diffractive |
| 4 | -17.477 | 10.852 | air |  |
| 5 | 33.759 | 3.8 | 1.4914 / 57.82 | element 3 |
| 6 | -19.64 | 18 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.76E-04 | 8.4E-07 | -5E-07 | -2.51E-08 |
| 2 | 0.077 | -9.94E-07 | -1.09E-06 | -3.12E-08 | -8.72E-10 |
| 3 | -55.4 | 3.56E-05 | 4.84E-07 | -2.35E-08 | 1.72E-10 |
| 6 | -22.8 | 6.07E-06 | -2.21E-07 | 7.16E-10 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -0.00264 | 5.59e-06 | 2.21e-07 |
| 3 | -0.00446 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 1 to 2 |  | 14.81 | mm | 0.15 | printed | Embodiment 2 and table with phi_Rt in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the object plane at 51.177 mm: the light leaves with -1.46 diopters. The picture
  stands upright for the eye, since it is turned over once more behind the objective of the camera.
- The expected focal length is the inverse of the printed power of the relay lens, glass and grooves
  together. It is printed for the green e line, for which the grooves are designed; the indices are
  for the d line.
- The patent also prints the power 0.0547 (1/mm) for the second group. The table gives 0.0314, the
  grooves alone 0.00892 as printed. The light leaves nearly parallel with the table as it stands, so
  the table is right.
- The design wavelength of the grooves is 0.54607 um.
- The table was read by an AI from the text of the patent and traced before it was taken.
