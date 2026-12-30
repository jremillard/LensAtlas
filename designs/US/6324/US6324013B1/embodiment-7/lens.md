# Collimating lens with diffractive grooves for a laser scanner, f 10 mm, NA 0.3

- lens: US6324013B1/embodiment-7
- source: US6324013B1
- example: Embodiment 7 in text.md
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
copier. Two elements: a negative and a positive element, grooves on the last face. The grooves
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
| 1 | -5.33 | 4.583 | 1.79092 | element 1 |
| 2 | -7.504 | 2.5 | air |  |
| 3 | 8.693 | 4.333 | 1.58252 | element 2 |
| 4 | -111.888 | 11.35348 | air | asphere, diffractive |

Materials are the refractive index at 780 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.0029 | 3.391E-04 | -1.4141E-06 | 5.272E-08 | -6.8888E-10 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -1.99482E-03 | 3.90224E-07 | -3.48724E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.06 | printed | Table 7 in text.md |
| f_1 | focal length of element 1, glass and grooves | surfaces 1 to 2 | -337.07 | mm | 0.34 | printed | Table 7 in text.md |
| f_2 | focal length of element 2, glass and grooves | surfaces 3 to 4 | 13.42 | mm | 0.02 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f`, `f_2`: these focal lengths follow from the glass and the grooves together. Programs that
  leave out the grooves find other values.
- The patent gives the grooves as a phase, b1 y² + b2 y⁴ + b3 y⁶ in radians at 780 nm. Here it is
  turned into an optical path by the factor 0.00078 / (2 π). The unit is not printed; the printed
  focal lengths of the elements prove it.
- The k of the patent is K + 1. Rays at the full aperture cross the axis within 1.3 um of each
  other.
- The aberration curves of the patent include a glass plate 0.417 mm thick with an index of 1.51 in
  front of the laser. It is not part of the table.
- The entrance pupil diameter is twice the focal length times the printed numerical aperture. The
  table counts from the side of the parallel light, so the laser stands in the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
