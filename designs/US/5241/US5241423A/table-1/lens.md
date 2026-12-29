# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.6

- lens: US5241423A/table-1
- source: US5241423A
- example: Table 1, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- object_field_mm: 72.0
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with a krypton fluoride laser (248 nm), by IBM,
from the patent "High resolution reduction catadioptric relay lens". Lenses in front of a beam
splitter cube send almost parallel light to a concave mirror. The mirror does most of the focusing,
and more lenses behind the cube form the picture on the wafer. All glass is fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of fused silica at 248 nm, as printed.

## System

- Object at a distance of 2.6936 from surface 1.
- Stop: surface 18.
- Numerical aperture at the object 0.12.
- Field: object heights up to 36.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 416.1907 | 15.6 | 1.5085507 | patent surface 101 |
| 2 | sphere | -352.6095 | 0.1 | air | patent surface 102 |
| 3 | sphere | 216.3507 | 9.9996 | 1.5085507 | patent surface 103 |
| 4 | sphere | -9143 | 100 | air | patent surface 104 |
| 5 | sphere | -165.0775 | 6 | 1.5085507 | patent surface 105 |
| 6 | sphere | -141.8095 | 6.4339 | air | patent surface 106 |
| 7 | sphere | -544.5087 | 9 | 1.5085507 | patent surface 107 |
| 8 | sphere | 276.6342 | 158.9991 | air | patent surface 108 |
| 9 | sphere | -106.1731 | 5 | 1.5085507 | patent surface 109 |
| 10 | sphere | -221.0308 | 95.9982 | air | patent surface 110 |
| 11 | sphere | 7177.482 | 15 | 1.5085507 | patent surface 111 |
| 12 | sphere | -235.2796 | 3 | air | patent surface 112 |
| 13 | sphere | -253.3041 | 15 | 1.5085507 | patent surface 113 |
| 14 | sphere | -367.28 | 18 | air | patent surface 114 |
| 15 | sphere | infinity | 75 | 1.5085507 | beam splitter cube, outside, patent surface 115 |
| 16 | sphere | infinity | 75 | 1.5085507 | beam splitter cube, diagonal, patent surface 116 |
| 17 | sphere | infinity | 24 | air | beam splitter cube, outside, patent surface 117 |
| 18 | sphere | -322.0703 | -24 | mirror | concave mirror, stop, patent surface 118 |
| 19 | sphere | infinity | -75 | 1.5085507 | beam splitter cube, outside, patent surface 117 |
| 20 | sphere | infinity | -75 | 1.5085507 | beam splitter cube, diagonal, patent surface 116 |
| 21 | sphere | infinity | -9 | air | beam splitter cube, outside, patent surface 119 |
| 22 | sphere | 267.7909 | -15 | 1.5085507 | patent surface 120 |
| 23 | sphere | 313.664 | -1 | air | patent surface 121 |
| 24 | sphere | -80.2329 | -16.4981 | 1.5085507 | patent surface 122 |
| 25 | sphere | -328.6877 | -5.8627 | air | patent surface 123 |
| 26 | sphere | -110.6656 | -18 | 1.5085507 | patent surface 124 |
| 27 | sphere | -56.8994 | -4.8224 | air | patent surface 125 |
| 28 | sphere | -65.4243 | -18 | 1.5085507 | patent surface 126 |
| 29 | sphere | 425.502 | -1.5 | air | patent surface 127 |
| 30 | sphere | 212.3753 | -3 | 1.5085507 | patent surface 128 |
| 31 | sphere | 756.9179 | -0.7043 | air | patent surface 129 |
| 32 | sphere | infinity |  |  | image |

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

- Surface 105: the patent prints the radius 165.0775 without a minus sign. With -165.0775 the image
  lies at the printed 0.7043 mm (0.70433), the magnification is 0.2000 and the light on the axis
  meets within 0.03 waves. As printed, the magnification would be 0.377 and there would be thousands
  of waves. So the sign is corrected here.
- The earlier patent US5089913A (same text) prints Table 1 without the second pass of the beam
  through one half of the cube. This one has it.
- Signs: the patent gives the radii from the mirror on as the light meets them there. Here they have
  the sign for one fixed direction.
- Field: the patent gives a circular field of 14.4 mm diameter on the wafer. With the reduction of 5
  times that is 72 mm on the mask.
- The stop is at the mirror, as the text says.
- The beam splitter cube sends the light to the side. Its diagonal is drawn straight here, as in the
  table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
