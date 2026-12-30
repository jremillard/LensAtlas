# Blue-laser disc optics with coupling lens, NA 0.85, example 4-2

- lens: US6876501B2/example-4-2
- source: US6876501B2
- example: Example 4-2
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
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

- Object at a distance of 9.3 from surface 1.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.828 | 0.8 | 1.52491/56.5 | asphere |
| 2 | 16.312 | 4.7 | air | asphere |
| 3 | 69.93 | 1.2 | 1.52491/56.5 | diffractive |
| 4 | -11.046 | 6 | air | asphere |
| 5 | infinity | -1 | air | aperture stop |
| 6 | 1.247 | 2.75 | 1.52491/56.5 | diffractive, asphere |
| 7 | -0.861 | 0.33 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.8068 | 1.3574E-03 | -3.0031E-02 | -4.1461E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -662.72 | -2.0667E-03 | -7.2622E-03 | -7.6379E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -3.9217 | 3.7182E-04 | 8.075E-04 | 1.1443E-04 | 5.3543E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.70271 | 2.0793E-02 | -2.5985E-03 | 4.9919E-03 | -2.2786E-04 | -9.5332E-04 | 4.6404E-05 | 1.7553E-04 | 2.143E-05 | -2.999E-05 |
| 7 | -27.384 | 1.3778E-01 | -3.2821E-01 | 2.6291E-01 | -7.8115E-02 | -2.5227E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.6978E-02 | 7.8786E-04 | -9.5788E-04 | -6.4481E-05 | 3.1466E-06 |
| 6 | -4.9893E-03 | -3.7597E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 77: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- US6898168B2 prints the same lens as its example 16. The places of the aspheres and grooves are
  exchanged there.
- The table was read by an AI from the text of the patent and traced before it was taken.
