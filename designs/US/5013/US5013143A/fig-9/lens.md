# Single plastic lens with parallel light inside, NA 0.47, terms up to the 40th power

- lens: US5013143A/fig-9
- source: US5013143A
- example: FIG. 9, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

An acrylic lens of one element for reading compact discs, by Combined Optical Industries. Its front
makes the light of the laser parallel and its back focuses it. So the thickness of the lens hardly
matters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.447 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: not given. Use 2.8. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.519161 | 3 | 1.4848 | asphere |
| 2 | -1.417649 | 2.924 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 | A32 | A34 | A36 | A38 | A40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -5.363691345E-04 | 7.449719096E-06 | -1.016339018E-07 | -1.966773871E-07 | 9.415059739E-07 | -3.062418961E-06 | 7.117879934E-06 | -1.21417399E-05 | 1.548568761E-05 | -1.494984713E-05 | 1.0999672E-05 | -6.179572934E-06 | 2.640773469E-06 | -8.496807584E-07 | 2.019350121E-07 | -3.430083471E-08 | 3.931383922E-09 | -2.719506445E-10 | 8.563070683E-12 |
| 2 | -1 | 5.125784921E-02 | -1.466651437E-02 | 5.212967886E-03 | -2.06884828E-03 | 8.779736656E-04 | -3.892564622E-04 | 1.770693412E-04 | -8.084716897E-05 | 3.591683212E-05 | -1.493001801E-05 | 5.571960943E-06 | -1.796544263E-06 | 4.835163117E-07 | -1.051493589E-07 | 1.784146723E-08 | -2.259924123E-09 | 2.001102091E-10 | -1.101287862E-11 | 2.828159074E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 2.924 | mm | 0.0117 | printed | focal lengths 13.447 and 2.924, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness is not printed. 3 mm is taken, as for the other lenses of the patent. The light is
  parallel inside, so another thickness gives the same focus.
- The printed term A(2) is one over twice the radius, so the base is a parabola (K = -1) with the
  printed radius.
- The object distance is the printed focal length of the front, 13.447 mm.
- The signs of the back are turned, because the patent counts them from the vertex into the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
