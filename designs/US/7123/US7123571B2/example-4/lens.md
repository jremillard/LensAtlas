# Two-element disc objective with a fold mirror, NA 0.85

- lens: US7123571B2/example-4
- source: US7123571B2
- example: Example 4
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A very flat objective for small disc drives with blue light. The first lens is a plastic block whose
slanted back mirrors the beam down by 90 degrees; the second, close to the disc, makes the last part
of the convergence. Three faces are aspheric. The table shows the path of the light unfolded,
without the mirror. From Philips.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.077 | 1.28 | 1.506 | block with a slanted mirror face, unfolded, asphere |
| 2 | -2.452 | 0.05 | air | asphere |
| 3 | 0.338 | 0.342 | 1.622 | asphere |
| 4 | infinity | 0.075 | air | air gap to the disc |
| 5 | infinity | 0.1 | 1.622 | cover layer of the disc |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2272049E+00 | 2.5404755E+01 | -3.2203916E+02 | 2.3442049E+03 | -9.920327E+03 | 2.25805E+04 | -2.1393565E+04 |
| 2 | 0 | -7.487518066406E-01 | 2.059066238403E+01 | -2.789924144745E+02 | 9.5543442294E+02 | 9.39233621466E+03 | -8.622516816104E+04 | 1.94388597663E+05 |
| 3 | 0 | 6.598967097043E+00 | -4.90422242433E+02 | 1.796059105596E+04 | -3.760490457697E+05 | 4.420836096485E+06 | -2.741400000371E+07 | 6.834092108378E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface before it |  | 0.1 | mm | 0.001 | printed | thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms are printed divided by a normalizing radius (1.0, 0.8 and 0.35 mm). They are converted
  to plain powers here.
- The mirror lies 0.73 mm behind the first face, in the plastic: 0.73 + 0.55 = 1.28 mm.
- For faces 2 and 3 the signs of all terms are the other way round than printed with the curvature.
  Only so does the depth of face 2 come out as printed (0.033 at the printed radius 0.368), and only
  so is the path difference 0.05 waves instead of 24 or no image at all.
- The printed focal length 0.588 is the pupil radius 0.5 divided by the numerical aperture. Traced
  near the axis it is 0.608.
- D_1 is printed as the pupil. The depth sag_1 = 0.104 shows that it is the radius, so the diameter
  is 1.0 mm.
- Of the other eight examples the patent prints only a part of the data.
- The table was read by an AI from the text of the patent and traced before it was taken.
