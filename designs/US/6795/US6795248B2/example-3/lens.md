# Optical disc lens or collimator, 4 elements, 1.7642 mm

- lens: US6795248B2/example-3
- source: US6795248B2
- example: Example 3 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7642
- wavelength_um: 0.405
- reading: AI

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Aberration
compensating optical element, optical system, optical pickup device, recorder and reproducer". It
has 4 elements and 4 aspheric surfaces. The focal length is 1.7642 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.405 um, first order. At another wavelength λ the path is φ λ / 0.405
  (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2.992. This is 2 x 1.76 x 0.85; the patent prints the numerical aperture
  0.85 on the disk side.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.495 | 1 | 1.52491 / 56.5 | element 1, asphere, diffractive |
| 2 | infinity | 5 | air |  |
| 3 | 2.074 | 2.4 | 1.52491 / 56.5 | element 2, asphere |
| 4 | 8.053 | 0.1 | air | asphere |
| 5 | 0.863 | 1.1 | 1.52491 / 56.5 | element 3, asphere |
| 6 | infinity | 0.24 | air |  |
| 7 | infinity | 0.1 | 1.61949 / 30 | element 4 |
| 8 | infinity | 0.0007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 27.605 | 1.9423E-03 | -1.4942E-03 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.12955 | -3.7832E-03 | 5.1667E-04 | -1.178E-03 | -2.0628E-04 | 2.5941E-05 | 1.4917E-04 | -5.1578E-05 |
| 4 | 47.554 | 1.3641E-02 | -2.9201E-02 | -9.3339E-03 | 3.3011E-02 | -2.2626E-02 | 0 | 0 |
| 5 | -0.71425 | 1.3647E-01 | -5.3414E-02 | 3.0269E-01 | -1.6898E-01 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.015 | 0.00066346 | -0.00080768 | 7.6448e-06 | -2.1018e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f36 | focal length of the objective lens | surfaces 3 to 6 | 1.76 | mm | 0.01 | printed | text of the examples in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the transparent cover layer of the disk. Real rays over the full
  numerical aperture of 0.85 meet the axis within 0.0004 mm of the paraxial focus, 0.001 mm behind
  the rear face of the cover layer or closer.
- The text prints the column of A12 for two of the surfaces without saying which. On the first and
  second face of the objective lens the rays meet as told above; on the third face they miss by 0.1
  mm or more.
- The grooves cancel the color fault of the objective lens. The second diffraction order is used:
  the optical path is 2 x (b2 h^2 + b4 h^4 + ...), with b as printed. With this factor the
  compensating element has no power, as the text says.
- The patent prints the same lens again as Example 6 (Table 7).
- US6865025B2 prints the same examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 0.08076453 here. The narrow beam on the axis meets at 0.0007;
  two separate calculations agree on this.
