# Blue-laser disc optics with collimator and beam expander, NA 0.85, example 2-6

- lens: US6876501B2/example-2-6
- source: US6876501B2
- example: Example 2-6
- type: optical disc lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

Optics between a blue laser diode and the disc. The objective has two lenses and a numerical
aperture of 0.85. Part of the lenses in front of it move along the axis. This changes how strongly
the light spreads and corrects the spherical aberration that comes from a disc of another thickness,
from heat or from another wavelength. Fine ring-shaped grooves on two faces correct the color error
when the laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at a distance of 14.318 from surface 1.
- Stop: surface 7, the diaphragm.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.804 | 1.5 | 1.52491/56.5 |  |
| 2 | -12.354 | 8 | air | asphere |
| 3 | -31.805 | 1.2 | 1.52491/56.5 |  |
| 4 | 17.383 | 2.5 | air | asphere |
| 5 | 21.056 | 1.5 | 1.52491/56.5 |  |
| 6 | -42.138 | 5 | air | diffractive, asphere |
| 7 | infinity | 0 | air | aperture stop |
| 8 | 2.24 | 2.3 | 1.52491/56.5 | diffractive, asphere |
| 9 | 5.44 | 0.1 | air | asphere |
| 10 | 0.849 | 1.1 | 1.52491/56.5 | asphere |
| 11 | infinity | 0.218 | air |  |
| 12 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.1152 | -1.0368E-04 | 1.5747E-04 | 1.9458E-06 | 0 | 0 | 0 | 0 |
| 4 | 1.3458 | -1.05E-05 | -4.3876E-06 | -2.2179E-05 | 0 | 0 | 0 | 0 |
| 6 | -133.39 | 4.7909E-05 | -6.2942E-05 | 8.6896E-06 | 0 | 0 | 0 | 0 |
| 8 | -0.034591 | -1.9458E-03 | 1.4238E-03 | -1.8833E-03 | 1.8744E-04 | 1.2949E-05 | 8.8928E-05 | -3.5496E-05 |
| 9 | 22.057 | 1.0346E-02 | -2.9696E-02 | -2.4668E-02 | 5.1817E-02 | -3.433E-02 | 0 | 0 |
| 10 | -0.75414 | 1.5243E-01 | -4.6739E-02 | 3.4088E-01 | -1.9156E-01 | 0 | 0 | 0 |

| surface | C2 |
|---|---|
| 6 | -2.0917E-03 |
| 8 | -1.8997E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_obj | focal length of the objective | surfaces 8 to 11 | 1.765 | mm | 0.0141 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 52: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of the reference condition (405 nm, 25° C). The patent also prints how they
  change with the wavelength, the temperature and the thickness of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
