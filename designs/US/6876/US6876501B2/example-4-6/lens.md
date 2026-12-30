# Blue-laser disc optics with coupling lens, NA 0.85, example 4-6

- lens: US6876501B2/example-4-6
- source: US6876501B2
- example: Example 4-6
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

- Object at a distance of 5 from surface 1.
- Stop: surface 5, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52491/56.5 |  |
| 2 | -6.056 | 2 | air | asphere |
| 3 | infinity | 1 | 1.52491/56.5 | diffractive |
| 4 | -19.86 | 5 | air | diffractive, asphere |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 1.194 | 2.65 | 1.52491/56.5 | asphere |
| 7 | -0.975 | 0.355 | air | asphere |
| 8 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.78224 | -6.5522E-04 | 7.6018E-05 | 1.4178E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -76.29 | 1.1179E-03 | 5.9633E-04 | 1.5178E-04 | 5.6734E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.68335 | 1.6203E-02 | 1.5491E-03 | 2.8929E-03 | -3.6771E-04 | -3.5822E-04 | 1.4842E-04 | 1.196E-04 | -3.023E-05 | -1.1052E-05 |
| 7 | -21.704 | 3.0802E-01 | -6.395E-01 | 5.8538E-01 | -2.1562E-01 | -2.5227E-04 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.2117E-02 | -5.5463E-04 | -1.6754E-04 | -8.4468E-05 | -3.4341E-06 |
| 4 | -1.1967E-02 | -3.3959E-04 | -6.3935E-05 | -6.8699E-05 | -1.6431E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 85: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- US6898168B2 prints the same lens as its example 20.
- The table was read by an AI from the text of the patent and traced before it was taken.
