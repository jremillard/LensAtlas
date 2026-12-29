# Lithography lens with a mirror for 248 nm, 1:5, NA 0.6

- lens: US5638218A/example-3
- source: US5638218A
- example: Third Experimental Example, tables 3A and 3B in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.248
- reading: AI

## Description

A lens for wafer steppers with an KrF laser, by Nikon, from the patent "Catadioptric projection
apparatus". It makes the picture of the mask five times smaller. The light goes through a first lens
group and a glass block with a beam splitter to a concave mirror. On the way back the beam splitter
turns it to the second lens group and the wafer. All lenses are of fused silica and have spherical
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material is fused silica. Its index is 1.50855 at 248 nm, the only wavelength of the patent.

## System

- Object at a distance of 109.938 from surface 1.
- Stop: surface 20.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.14.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 905.902 | 21.468 | SiO2 |  |
| 2 | sphere | -481.69 | 6.199 | air |  |
| 3 | sphere | 279.015 | 40 | SiO2 |  |
| 4 | sphere | 440.354 | 108.173 | air |  |
| 5 | sphere | -474.219 | 24.325 | SiO2 |  |
| 6 | sphere | 207.011 | 26.515 | air |  |
| 7 | sphere | 147.32 | 15.819 | SiO2 |  |
| 8 | sphere | 139.408 | 26.093 | air |  |
| 9 | sphere | 206.314 | 35.344 | SiO2 |  |
| 10 | sphere | -448.575 | 9.545 | air |  |
| 11 | sphere | 663.422 | 10 | SiO2 |  |
| 12 | sphere | 178.897 | 97.008 | air |  |
| 13 | sphere | 1331.306 | 14.81 | SiO2 |  |
| 14 | sphere | -1438.568 | 0.1 | air |  |
| 15 | sphere | 158.964 | 16.767 | SiO2 |  |
| 16 | sphere | 140.896 | 117.293 | air |  |
| 17 | sphere | infinity | 140 | SiO2 | beam splitter |
| 18 | sphere | infinity | 20 | SiO2 |  |
| 19 | sphere | -727.538 | 7.5 | air |  |
| 20 | sphere | -354.636 | -7.5 | mirror | concave mirror |
| 21 | sphere | -727.538 | -20 | SiO2 |  |
| 22 | sphere | infinity | -85 | SiO2 | beam splitter |
| 23 | sphere | infinity | 85 | mirror | folding mirror inside the beam splitter, drawn straight |
| 24 | sphere | infinity | 1.028 | air |  |
| 25 | sphere | 61.982 | 9.584 | SiO2 |  |
| 26 | sphere | 104.241 | 0.231 | air |  |
| 27 | sphere | 58.925 | 4.902 | SiO2 |  |
| 28 | sphere | 47.424 | 5.638 | air |  |
| 29 | sphere | 101.843 | 7.511 | SiO2 |  |
| 30 | sphere | -755.266 | 0.963 | air |  |
| 31 | sphere | -398.152 | 19.613 | SiO2 |  |
| 32 | sphere | -477.463 | 0.5 | air |  |
| 33 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.50855. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text in front of the table, object and image height |
| image | paraxial image behind the last surface of the table |  | 0.5 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name one. Both sides are telecentric, so the stop is close to the
  concave mirror, which is taken.
- The beam splitter is a glass block of 170 x 170 x 140 mm. The table is drawn straight: the flat
  mirror inside the block turns the light by 90 degrees in the machine.
- Field: the patent prints the heights of object and image in nm. They are in mm.
- Magnification: the text says 4:1, but also object heights up to 70.7 and image heights up to
  14.14, which is 5:1. The table gives exactly 5:1, so 4:1 is a mistake.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
