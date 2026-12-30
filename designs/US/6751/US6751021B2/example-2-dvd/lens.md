# Objective lens for DVD and CD with a diffractive face, set to DVD, NA 0.65

- lens: US6751021B2/example-2-dvd
- source: US6751021B2
- example: Example 2, orders (-2, -2), Tables 1 and 2, DVD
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
a diffractive structure. It uses the order -2 for DVD and -2 for CD, so that the light is sharp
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
| 2 | sphere | 2.43 | 2.816 | 1.7757 | glass body, SFL56 |
| 3 | sphere | infinity | 0.775 | air |  |
| 4 | sphere | infinity | 0.6 | 1.5796 | disc, polycarbonate |
| 5 | sphere | infinity |  |  | image, the layer with the data |

Materials are refractive indices.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0.2325 | -0.004217 | 0.0006694 | 0.0004836 | -0.0002369 | 6.016E-05 | -6.795E-06 | 1.714E-07 |

Diffractive terms:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.007263042 | -0.005856526 | 0.0008390776 |


## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na | numerical aperture at the image: index times sine of the angle of the edge ray in the disc | edge of the pupil | 0.65 |  | 0.013 | printed | text.md: converging beam of NA = 0.65 and 0.45 |
| spot | largest distance of a ray from the axis in the image plane | full pupil | 0 | mm | 0.0008 | printed | Table 2, text.md: free working distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive structure is on the side of the light source (text: "arranged on the side of the
  objective lens 10 facing the radiation source"). A trace agrees: there the light is sharp and the
  printed aperture follows, on the flat back it is not.
- The disc is 0.6 mm thick, the usual value for DVD; the patent prints only its index.
- Ray trace: focal length 2.750 mm, numerical aperture 0.659, rays within 0.3 um of the axis at the
  printed distance.
- Thickness calculated: the patent prints one thickness, "2.53 nm" (mm is meant), for all five
  examples. Examples 1 and 5 are sharp with it. This one is not at the printed distances: its rays
  miss the axis by up to 122 um. With 2.835 mm (acrylic layer included) the light is sharp for DVD
  and for CD at once. A change of the radius, of B2, of A or of the distance to the disc instead
  leaves rays 5 to 40 um off in at least one of the two beams.
- The table was read by an AI from the text of the patent and traced before it was taken.
