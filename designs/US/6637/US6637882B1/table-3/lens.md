# Eye viewing device for the retina, imaging system, 5 lenses

- lens: US6637882B1/table-3
- source: US6637882B1
- example: Tables 3 and 4 in text.md
- type: ophthalmoscope
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The viewing path of a hand-held ophthalmoscope by Welch Allyn that looks at the retina through a
pupil that is not widened. A strongly aspheric plastic objective lens near the eye forms a picture
of the retina, a small two-lens group forms it again, and a two-lens eyepiece shows it to the
observer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent names only the
  materials for the plastics and gives six-digit codes for the glasses (699301, 517642). Used here:
  acrylic 1.4917, styrene 1.5905, polarizer 1.5.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Aperture: 3.2 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves the instrument for the eye. The last thickness is the eye
  relief, and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26.5 | air | pupil of the patient's eye |
| 2 | 8.509485 | 9.5 | 1.4917 | objective lens, acrylic, asphere |
| 3 | 46.5 | 49.04 | air |  |
| 4 | infinity | 0.13 | air | stop, a hole of 3.2 mm in a metal plate |
| 5 | infinity | 0.28 | 1.5 | polarizer |
| 6 | infinity | 0.55 | air |  |
| 7 | 8.754023 | 6.35 | 1.4917 | imaging lens, acrylic, asphere |
| 8 | -3.919968 | 0.45 | air | asphere |
| 9 | -4.389902 | 3 | 1.5905 | imaging lens, styrene, asphere |
| 10 | -69.71747 | 20.879 | air |  |
| 11 | infinity | 6.64 | air | intermediate image, field stop |
| 12 | -90.422 | 5 | 1.699 / 30.1 | eyepiece |
| 13 | -16.490875 | 2 | air |  |
| 14 | 19 | 5 | 1.517 / 64.2 | eyepiece |
| 15 | -19 | 12.5 | air |  |
| 16 | infinity |  | air | pupil of the observer's eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.42796 | 2.46E-04 | -5.3906E-07 | -5.1989E-09 | 2.8038E-11 |
| 7 | -2.79923 | 1.9656E-05 | 4.5561E-06 | -3.9069E-06 | -1.7903E-08 |
| 8 | -1.816998 | 5.9368E-06 | -3.6825E-05 | -5.7481E-06 | 7.1492E-07 |
| 9 | -2.113129 | -1.42E-04 | -3.319E-05 | -9.9715E-06 | 2.8898E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence | convergence of the light at the eye | paraxial, for parallel light from the patient's eye | 0 | 1/m | 0.3 | printed | text, "rays pass through cornea 15 in a collimated formation", "conjugate to the viewer's retina" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: the second picture of the retina lies 20.74 mm behind surface 10, where the table has
  its plane at 20.879 mm; the light leaves with 0.22 diopters. The focal length of the objective
  lens is 19.6 mm (the text wants 15 to 25), that of the imaging lens 15.8 mm (10 to 20).
- The table prints 6.6400 as the radius of the plane of the intermediate image, the same number as
  the space behind it. It is taken as a slip; a plane without glass has no effect.
- The table prints the thickness of the metal plate and the polarizer. The radius of surface 8 is
  -3.91996 in the table and -3.919968 in the claim.
- The table was read by an AI from the text of the patent and traced before it was taken.
