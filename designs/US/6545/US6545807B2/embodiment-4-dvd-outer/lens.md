# Objective for DVD and CD with two ring zones, DVD, outer zone, NA 0.6

- lens: US6545807B2/embodiment-4-dvd-outer
- source: US6545807B2
- example: Table 11 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.6
- wavelength_um: 0.657
- reading: AI

## Description

A plastic objective lens by Pentax (Asahi Kogaku) that keeps its spherical aberration when its
refractive index changes with temperature. Fine rings on one surface work together with the aspheric
lens. This is the fourth embodiment. One lens reads DVDs with red light through 0.6 mm of plastic
and CDs with infrared light through 1.2 mm. The rings balance the thicker cover of the CD.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 657 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.657 um, first order. At another wavelength λ the path is φ λ / 0.657 (λ in um). A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 4.032.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.129 | 2.21 | 1.54059 | element 1, asphere, diffractive |
| 2 | -8.45 | 1.7399 | air | asphere |
| 3 | infinity | 0.6 | 1.57985 | disc cover layer |
| 4 | infinity | 3.94479e-05 | air | to the image |

Materials are refractive indices at 657 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -6.72E-04 | -1.462E-05 | -8.692E-05 | 2.19E-05 | -5.361E-06 |
| 2 | 0 | 1.602E-02 | -3.268E-03 | 1.299E-04 | 3.203E-05 | -3.745E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -1.68221E-03 | -5.256E-04 | -5.913E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 657 nm | 3.36 | mm | 0.0672 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front surface has two zones with different shape: inside 1.69 mm from the axis the common
  zone, outside it the zone for DVD only. Each zone is a file of its own.
- The patent does not print the index of the disc cover layer. Polycarbonate is used, 1.5798.
- The free working distance is not printed; it is calculated so that the light comes together behind
  the cover layer.
- The table was read by an AI from the text of the patent and traced before it was taken.
