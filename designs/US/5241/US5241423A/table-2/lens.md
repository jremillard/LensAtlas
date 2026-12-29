# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.6

- lens: US5241423A/table-2
- source: US5241423A
- example: Table 2, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- object_field_mm: 150
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with a krypton fluoride laser (248 nm), by IBM,
from the patent "High resolution reduction catadioptric relay lens". Lenses in front of a beam
splitter cube send almost parallel light to a concave mirror. The mirror does most of the focusing,
and more lenses behind the cube form the picture on the wafer. A lens stands in front of the mirror
and is passed twice. All glass is fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of fused silica at 248 nm, as printed.

## System

- Object at a distance of 114.6494 from surface 1.
- Stop: surface 22.
- Numerical aperture at the object 0.12.
- Field: object heights up to 75.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1792.5223 | 19.0019 | 1.5085507 | patent surface 201 |
| 2 | sphere | -866.1057 | 0.005 | air | patent surface 202 |
| 3 | sphere | 322.7983 | 24.9952 | 1.5085507 | patent surface 203 |
| 4 | sphere | 612.9103 | 94.9297 | air | patent surface 204 |
| 5 | sphere | -365.5172 | 20.9984 | 1.5085507 | patent surface 205 |
| 6 | sphere | 272.002 | 26.1477 | air | patent surface 206 |
| 7 | sphere | 180.1773 | 20.9943 | 1.5085507 | patent surface 207 |
| 8 | sphere | 162.6329 | 26.7939 | air | patent surface 208 |
| 9 | sphere | 222.2809 | 35.0014 | 1.5085507 | patent surface 209 |
| 10 | sphere | -382.3895 | 0.0034 | air | patent surface 210 |
| 11 | sphere | 628.8815 | 19.0011 | 1.5085507 | patent surface 211 |
| 12 | sphere | 176.4534 | 97.4083 | air | patent surface 212 |
| 13 | sphere | 1180.4521 | 19.0039 | 1.5085507 | patent surface 213 |
| 14 | sphere | -1466 | 0.5012 | air | patent surface 214 |
| 15 | sphere | 165.2104 | 19.8943 | 1.5085507 | patent surface 215 |
| 16 | sphere | 144.1937 | 87.6403 | air | patent surface 216 |
| 17 | sphere | infinity | 85 | 1.5085507 | beam splitter cube, outside, patent surface 217 |
| 18 | sphere | infinity | 85 | 1.5085507 | beam splitter cube, diagonal, patent surface 218 |
| 19 | sphere | infinity | 0 | air | beam splitter cube, outside, patent surface 219 |
| 20 | sphere | infinity | 20 | 1.5085507 | patent surface 220 |
| 21 | sphere | -727.5375 | 7.4995 | air | patent surface 221 |
| 22 | sphere | -354.6364 | -7.4995 | mirror | concave mirror, stop, patent surface 222 |
| 23 | sphere | -727.5375 | -20 | 1.5085507 | patent surface 221 |
| 24 | sphere | infinity | 0 | air | patent surface 220 |
| 25 | sphere | infinity | -85 | 1.5085507 | beam splitter cube, outside, patent surface 219 |
| 26 | sphere | infinity | -85 | 1.5085507 | beam splitter cube, diagonal, patent surface 218 |
| 27 | sphere | infinity | -1 | air | beam splitter cube, outside, patent surface 223 |
| 28 | sphere | -60.0903 | -9.5832 | 1.5085507 | patent surface 224 |
| 29 | sphere | -112.4998 | -0.1 | air | patent surface 225 |
| 30 | sphere | -59.7906 | -4.9017 | 1.5085507 | patent surface 226 |
| 31 | sphere | -47.6875 | -5.6044 | air | patent surface 227 |
| 32 | sphere | -102.4535 | -7.511 | 1.5085507 | patent surface 228 |
| 33 | sphere | 602.3941 | -1 | air | patent surface 229 |
| 34 | sphere | 388.6705 | -19.6132 | 1.5085507 | patent surface 230 |
| 35 | sphere | 578.1068 | -0.5 | air | patent surface 231 |
| 36 | sphere | infinity |  |  | image |

The number in the material column is the index at the wavelength of the laser. A mirror sends the
light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.04 mm behind the printed one. The light on the axis meets within 0.8
  waves at the best focus, which is 0.037 mm from the printed place. The table is right except for
  perhaps a rounded digit.
- Signs: the patent gives the radii after the mirror as the light meets them there. Here they have
  the sign for one fixed direction, and so do the lens surfaces next to the mirror that are passed
  twice.
- Field: the patent gives a circular field of 30 mm diameter on the wafer. With the reduction of 5
  times that is 150 mm on the mask.
- The stop is at the mirror, as the text says.
- The beam splitter cube sends the light to the side. Its diagonal is drawn straight here, as in the
  table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
