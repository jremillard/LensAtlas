# Lithography lens with a mirror for 248 nm, 1:4, NA 0.52

- lens: US5638218A/example-1
- source: US5638218A
- example: First Experimental Example, tables 1A and 1B in text.md
- type: lithography, mirrors and lenses
- elements: 10
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.52
- wavelength_um: 0.248
- reading: AI

## Description

A lens for wafer steppers with an KrF laser, by Nikon, from the patent "Catadioptric projection
apparatus". It makes the picture of the mask four times smaller. The light goes through a first lens
group and a glass block with a beam splitter to a concave mirror. On the way back the beam splitter
turns it to the second lens group and the wafer. All lenses are of fused silica and have spherical
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material is fused silica. Its index is 1.50855 at 248 nm, the only wavelength of the patent.

## System

- Object at a distance of 79.555 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.13.
- Field: image heights up to 15.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 544.104 | 29.993 | SiO2 |  |
| 2 | sphere | -690.348 | 220.022 | air |  |
| 3 | sphere | 163.698 | 28.363 | SiO2 |  |
| 4 | sphere | -1454.029 | 0.1 | air |  |
| 5 | sphere | 479.752 | 11.55 | SiO2 |  |
| 6 | sphere | 135.085 | 70.23 | air |  |
| 7 | sphere | -162.959 | 9.136 | SiO2 |  |
| 8 | sphere | -1100.629 | 67.991 | air |  |
| 9 | sphere | 914.175 | 30 | SiO2 |  |
| 10 | sphere | -168.863 | 3.853 | air |  |
| 11 | sphere | -151.767 | 20.691 | SiO2 |  |
| 12 | sphere | -255.538 | 2 | air |  |
| 13 | sphere | infinity | 130 | SiO2 | beam splitter |
| 14 | sphere | infinity | 12 | air |  |
| 15 | sphere | -315.267 | -12 | mirror | concave mirror |
| 16 | sphere | infinity | -77 | SiO2 | beam splitter |
| 17 | sphere | infinity | 77 | mirror | folding mirror inside the beam splitter, drawn straight |
| 18 | sphere | infinity | 7.24 | air |  |
| 19 | sphere | -210.907 | 8 | SiO2 |  |
| 20 | sphere | -277.733 | 0.15 | air |  |
| 21 | sphere | 118.648 | 12.824 | SiO2 |  |
| 22 | sphere | 862.345 | 0.652 | air |  |
| 23 | sphere | 74.314 | 23.151 | SiO2 |  |
| 24 | sphere | 55.31 | 3.95 | air |  |
| 25 | sphere | 76.333 | 11.187 | SiO2 |  |
| 26 | sphere | -3320.501 | 5 | air |  |
| 27 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.50855. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text in front of the table |
| image | paraxial image behind the last surface of the table |  | 5 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name one. Both sides are telecentric, so the stop is close to the
  concave mirror, which is taken.
- The beam splitter is a glass block of 154 x 154 x 130 mm. The table is drawn straight: the flat
  mirror inside the block turns the light by 90 degrees in the machine.
- Field: the patent prints the heights of object and image in nm. They are in mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
