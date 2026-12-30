# Blue-laser disc optics with coupling lens, NA 0.85, example 4-5

- lens: US6876501B2/example-4-5
- source: US6876501B2
- example: Example 4-5
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Optics between a blue laser diode and the disc. The objective has one lens and a numerical aperture
of 0.85. Part of the lenses in front of it move along the axis. This changes how strongly the light
spreads and corrects the spherical aberration that comes from a disc of another thickness, from heat
or from another wavelength. Fine ring-shaped grooves on two faces correct the color error when the
laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d7 | d8 |
|---|---|---|---|---|
| 1 | 9.3 | 4.7 | 0.33 | 0.1 |
| 2 | 10.398 | 3.602 | 0.317 | 0.15 |
| 3 | 11.228 | 2.772 | 0.301 | 0.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.158 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 15.692 | d2 | air | asphere |
| 3 | -32.332 | 1.2 | 1.52491/56.5 | diffractive |
| 4 | -7.369 | 6.15 | air | asphere |
| 5 | infinity | -1.15 | air | aperture stop |
| 6 | 1.247 | 2.75 | 1.52491/56.5 | diffractive, asphere |
| 7 | -0.861 | d7 | air | asphere |
| 8 | infinity | d8 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 229.97 | -1.2113E-03 | -2.3094E-02 | 5.7097E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -716.51 | -5.014E-04 | -1.5428E-02 | -5.7871E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.5799 | 5.3861E-05 | 8.2843E-04 | 1.2847E-04 | 2.2449E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.70271 | 2.0793E-02 | -2.5985E-03 | 4.9919E-03 | -2.2786E-04 | -9.5332E-04 | 4.6404E-05 | 1.7553E-04 | 2.143E-05 | -2.999E-05 |
| 7 | -27.384 | 1.3778E-01 | -3.2821E-01 | 2.6291E-01 | -7.8115E-02 | -2.5227E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.6939E-02 | 6.4086E-04 | -9.2105E-04 | -4.4088E-05 | 4.2021E-06 |
| 6 | -4.9893E-03 | -3.7597E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | paraxial image distance | position 1, in the disc | 0.1 | mm | 0.005 | printed | table 83: depth of the recording layer |
| image_2 | paraxial image distance | position 2, in the disc | 0.15 | mm | 0.005 | printed | table 83: depth of the recording layer |
| image_3 | paraxial image distance | position 3, in the disc | 0.2 | mm | 0.005 | printed | table 83: depth of the recording layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- US6898168B2 prints the same lens as its example 19.
- The table was read by an AI from the text of the patent and traced before it was taken.
