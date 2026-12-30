# Objective lens for DVD and CD with a diffractive face, set to DVD, NA 0.65

- lens: US6751021B2/example-1-dvd
- source: US6751021B2
- example: Example 1, orders (-1, -1), Tables 1 and 2, DVD
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: not given
- half_field_deg: 0
- numerical_aperture: 0.65
- wavelength_um: 0.66
- reading: AI

## Description

A single lens by Philips that reads both DVD (660 nm) and CD (780 nm). The body is glass with a
spherical front; a layer of acrylic, 0.019 mm thick, gives the front its aspheric shape and carries
a diffractive structure. It uses the order -1 for DVD and -1 for CD, so that the light is sharp
through both thicknesses of disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis.
- The refractive indices are those at 660 nm.
- Asphere: z = sum of A_n r^n, where r is the distance from the axis. There is no radius: A2 takes
  its place.
- Diffractive surface: it adds the optical path C2 r² + C4 r⁴ + C6 r⁶ in mm, at the wavelength of
  this file. The patent prints the phase m (A r² + G r⁴ + H r⁶), so C2 = m λ A / (2 π) and so on.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.58.
- Half field: 0 degrees.
- Wavelengths: 0.66 um. The main one is 0.66 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | diffractive | infinity | 0.019 | 1.564 | stop; acrylic layer, even asphere with a diffractive structure |
| 2 | sphere | 2.43 | 2.511 | 1.7757 | glass body, SFL56 |
| 3 | sphere | infinity | 0.945 | air |  |
| 4 | sphere | infinity | 0.6 | 1.5796 | disc, polycarbonate |
| 5 | sphere | infinity |  |  | image, the layer with the data |

Materials are refractive indices.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0.2398 | -0.003265 | -0.0001641 | 0.001011 | -0.0003322 | 2.129E-05 | 1.224E-05 | -2.075E-06 |

Diffractive terms:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.00314444 | -0.005597807 | 0.0008796239 |


## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na | numerical aperture at the image: index times sine of the angle of the edge ray in the disc | edge of the pupil | 0.65 |  | 0.005 | printed | text.md: converging beam of NA = 0.65 and 0.45 |
| spot | largest distance of a ray from the axis in the image plane | full pupil | 0 | mm | 0.0015 | printed | Table 2, text.md: free working distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say which face has the diffractive structure. On the aspheric front the light
  is sharp and the printed aperture follows; on the flat back it is not.
- The disc is 0.6 mm thick, the usual value for DVD; the patent prints only its index.
- Ray trace: focal length 2.750 mm, numerical aperture 0.655, rays within 1.1 um of the axis at the
  printed distance. Moving the disc by a few um makes the light still sharper.
- The patent prints the thickness as "2.53 nm"; mm is meant. It is taken as the thickness with the
  acrylic layer.
- Examples 2, 3 and 4 are left out: their light is not sharp (rays 70 to 120 um off), so a term is
  misprinted, probably B2.
- The table was read by an AI from the text of the patent and traced before it was taken.
