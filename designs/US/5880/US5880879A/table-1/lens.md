# Infrared objective with a diffractive surface

- lens: US5880879A/table-1
- source: US5880879A
- example: Table I (FIG. 1)
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: germanium, silicon
- configurations: 1
- object: infinity
- focal_length_mm: 45.04
- f_number: not given
- half_field_deg: 11.13
- wavelength_um: 3 to 5
- reading: AI

## Description

A lens for thermal cameras in the 3 to 5 um band. It has a germanium meniscus with an aspheric
back, an open stop, a germanium lens with the main power, and a flat silicon window. The flat back
of the second lens carries a diffractive surface, a pattern of fine rings. Diffraction bends long
wavelengths more than short ones, the opposite of what glass does, so it cancels the
color error of the germanium.

![FIG. 1](../figures/fig-1.png)

![FIG. 6, the aberrations](../figures/fig-6.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Asphere: z = curv Y² / (1 + sqrt(1 - (1+K) curv² Y²)) + A4 Y⁴ + A6 Y⁶ + A8 Y⁸ + A10 Y¹⁰.
- Diffractive surface: φ(R) = C2 R² + C4 R⁴ + C6 R⁶ + C8 R⁸ + C10 R¹⁰. The patent names them C1 to
  C5 and does not state the unit. It is read as the optical path added in mm at the design wavelength of 4 um, first
  order. A negative C2 focuses. In radians it is 2π φ / 0.004.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: not given. Use 20. No expected value depends on it.
- Fields, field angle in deg, in y: 0, 5.619, 7.843, 9.476, 11.13. They are the ones of FIG. 5.
- Wavelengths: 4, 3, 5 um. The main one is 4 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.694 | 4.0 | germanium |  |
| 2 | 45.862618 | 32.4129 | air | asphere; the patent prints the curvature 0.02180425 |
| 3 | infinity | 9.7375 | air | stop |
| 4 | 130.85 | 6.0 | germanium |  |
| 5 | infinity | 10.9476 | air | diffractive |
| 6 | infinity | 3.0 | silicon | window |
| 7 | infinity | 23.0 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.84182E-07 | 1.65762E-10 | 5.06262E-13 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -3.3364E-04 | 2.2959E-07 | 9.4152E-10 | -8.7409E-12 | 1.4345E-14 |

The patent names the materials but gives no indices. These come from published dispersion
formulas, not from the patent:

| material | 3 um | 4 um | 5 um | formula |
|---|---|---|---|---|
| germanium | 4.044681 | 4.024721 | 4.015778 | Burnett 2016 |
| silicon | 3.432322 | 3.425300 | 3.422067 | Salzberg and Villa 1957 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | paraxial image height, f tan(angle), magnitude | 11.13 deg, 4 um | 8.86 | mm | 0.035 | printed | axis of FIG. 6B and 6C |
| dist100 | distortion against f tan(angle) | 11.13 deg, 4 um | -2.5 | % | 0.2 | plot | FIG. 6C |
| dist75 | distortion against f tan(angle) | 0.75 of the image height, 4 um | -1.44 | % | 0.15 | plot | FIG. 6C |
| dist50 | distortion against f tan(angle) | 0.5 of the image height, 4 um | -0.65 | % | 0.1 | plot | FIG. 6C |
| fc_x | sagittal focus from the image plane | 11.13 deg, 4 um | -0.055 | mm | 0.02 | plot | FIG. 6B, curve X |
| fc_y | tangential focus from the image plane | 11.13 deg, 4 um | 0.175 | mm | 0.03 | plot | FIG. 6B, curve Y |
| focus3 | paraxial focus from the image plane | 3 um | -0.063 | mm | 0.015 | plot | FIG. 6A |
| focus4 | paraxial focus from the image plane | 4 um | -0.013 | mm | 0.015 | plot | FIG. 6A |
| focus5 | paraxial focus from the image plane | 5 um | -0.105 | mm | 0.015 | plot | FIG. 6A |

`ih` is the test of the focal length: 8.86 / tan(11.13 deg) = 45.04. The curves are in
`curves/distortion.csv` and `curves/field_curvature.csv`. A positive focus is farther from the lens.

## Printed but not compared

- FIG. 5, the ray aberrations: not read from the plots yet, and they need the aperture.

## Notes

- `focus3` and `focus5` depend on the dispersion formulas, which the patent does not name.
- A second AI compared the numbers with the source and found no mistake.
