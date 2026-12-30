# Collimating lens with diffractive grooves for a laser scanner, f 10 mm, NA 0.3

- lens: US6324013B1/embodiment-8
- source: US6324013B1
- example: Embodiment 8 in text.md
- type: collimator lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- half_field_deg: 2
- wavelength_um: 0.78
- reading: AI

## Description

Makes the light of a laser diode parallel before it meets the turning mirror of a laser printer or
copier. Two elements: a negative and a positive element with grooves on both faces. The grooves
balance the change of the refractive index with the color, so that the focus stays when the laser
diode jumps to another wavelength.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.78 um, first order. At another wavelength λ the path is φ λ / 0.78 (λ in um). A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 6.
- Half field: 2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.31 | 4.167 | 1.76202 | element 1 |
| 2 | -16.105 | 2.205 | air |  |
| 3 | 10.762 | 3.833 | 1.58252 | element 2, asphere, diffractive |
| 4 | -10.668 | 12.68121 | air | asphere, diffractive |

Materials are the refractive index at 780 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.0303 | -2.4556E-04 | -6.4251E-07 | -4.8167E-09 | -3.9804E-09 |
| 4 | -0.05076 | 2.5614E-04 | -8.5583E-07 | -6.7217E-08 | -1.7498E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -6.94196E-04 | 7.43045E-07 | 1.43966E-09 |
| 4 | -5.64953E-04 | 3.70983E-07 | 7.71871E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.06 | printed | Table 8 in text.md |
| f_1 | focal length of element 1, glass and grooves | surfaces 1 to 2 | -22.09 | mm | 0.022 | printed | Table 8 in text.md |
| f_2 | focal length of element 2, glass and grooves | surfaces 3 to 4 | 9.64 | mm | 0.02 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints b1 of both groove surfaces with "x 10", -5.592 x 10 and -4.5509 x 10. A zero in
  the power of ten is lost: it is 10 to the power 0. With -5.592 and -4.5509 the printed focal
  length of element 2 and of the whole lens come out and the light is sharp on the axis; as printed
  the focal length is 7.84 mm.
- `f`, `f_2`: these focal lengths follow from the glass and the grooves together. Programs that
  leave out the grooves find other values.
- The patent gives the grooves as a phase, b1 y² + b2 y⁴ + b3 y⁶ in radians at 780 nm. Here it is
  turned into an optical path by the factor 0.00078 / (2 π). The unit is not printed; the printed
  focal lengths of the elements prove it.
- The k of the patent is K + 1. Rays at the full aperture cross the axis within 0.4 um of each
  other.
- The aberration curves of the patent include a glass plate 0.417 mm thick with an index of 1.51 in
  front of the laser. It is not part of the table.
- The entrance pupil diameter is twice the focal length times the printed numerical aperture. The
  table counts from the side of the parallel light, so the laser stands in the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
