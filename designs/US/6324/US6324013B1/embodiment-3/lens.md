# Collimating lens with diffractive grooves for a laser scanner, f 10 mm, NA 0.3

- lens: US6324013B1/embodiment-3
- source: US6324013B1
- example: Embodiment 3 in text.md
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
copier. Two elements: a negative element with grooves on both faces and a positive one. The grooves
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
| 1 | -6.702 | 4.055 | 1.58252 | element 1, asphere, diffractive |
| 2 | -10.378 | 0.366 | air | asphere, diffractive |
| 3 | 25.913 | 3 | 1.76202 | element 2 |
| 4 | -11.691 | 11.97867 | air |  |

Materials are the refractive index at 780 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.202 | -5.8734E-04 | 1.2009E-05 | -1.5243E-07 | 2.8266E-08 |
| 2 | -0.32938 | 6.3675E-05 | 8.278E-06 | 2.7643E-08 | 2.8441E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 2.63427E-03 | 1.51365E-05 | -6.69926E-09 |
| 2 | -3.36633E-03 | -7.66222E-06 | -9.15253E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.06 | printed | Table 3 in text.md |
| f_1 | focal length of element 1, glass and grooves | surfaces 1 to 2 | -69.1 | mm | 0.069 | printed | Table 3 in text.md |
| f_2 | focal length of element 2, glass and grooves | surfaces 3 to 4 | 10.95 | mm | 0.02 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f`, `f_1`: these focal lengths follow from the glass and the grooves together. Programs that
  leave out the grooves find other values.
- The patent gives the grooves as a phase, b1 y² + b2 y⁴ + b3 y⁶ in radians at 780 nm. Here it is
  turned into an optical path by the factor 0.00078 / (2 π). The unit is not printed; the printed
  focal lengths of the elements prove it.
- The k of the patent is K + 1. Rays at the full aperture cross the axis within 0.5 um of each
  other.
- The aberration curves of the patent include a glass plate 0.417 mm thick with an index of 1.51 in
  front of the laser. It is not part of the table.
- The entrance pupil diameter is twice the focal length times the printed numerical aperture. The
  table counts from the side of the parallel light, so the laser stands in the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
