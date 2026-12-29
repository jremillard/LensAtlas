# Lithography lens with a mirror for 193.3 nm, 1:4, NA 0.6

- lens: US5638218A/example-2
- source: US5638218A
- example: Second Experimental Example, tables 2A and 2B in text.md
- type: lithography, mirrors and lenses
- elements: 11
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1933
- reading: AI

## Description

A lens for wafer steppers with an ArF laser, by Nikon, from the patent "Catadioptric projection
apparatus". It makes the picture of the mask four times smaller. The light goes through a first lens
group and a glass block with a beam splitter to a concave mirror. On the way back the beam splitter
turns it to the second lens group and the wafer. All lenses are of fused silica and have spherical
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material is fused silica. Its index is 1.56019 at 193.3 nm, the only wavelength of the patent.

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 536.013 | 16.544 | SiO2 |  |
| 2 | sphere | -847.69 | 167.282 | air |  |
| 3 | sphere | 568.928 | 15 | SiO2 |  |
| 4 | sphere | 231.891 | 0.1 | air |  |
| 5 | sphere | 168.349 | 16.292 | SiO2 |  |
| 6 | sphere | 256.785 | 178.436 | air |  |
| 7 | sphere | -120.385 | 15 | SiO2 |  |
| 8 | sphere | -135.884 | 18.008 | air |  |
| 9 | sphere | 376.915 | 15 | SiO2 |  |
| 10 | sphere | 663.107 | 63.216 | air |  |
| 11 | sphere | 938.059 | 15 | SiO2 |  |
| 12 | sphere | -6973.121 | 0.1 | air |  |
| 13 | sphere | infinity | 150 | SiO2 | beam splitter |
| 14 | sphere | infinity | 11.882 | air |  |
| 15 | sphere | -325.736 | -11.882 | mirror | concave mirror |
| 16 | sphere | infinity | -90 | SiO2 | beam splitter |
| 17 | sphere | infinity | 90 | mirror | folding mirror inside the beam splitter, drawn straight |
| 18 | sphere | infinity | 2.706 | air |  |
| 19 | sphere | -343.777 | 9.5 | SiO2 |  |
| 20 | sphere | -628.758 | 0.1 | air |  |
| 21 | sphere | 85.411 | 9.5 | SiO2 |  |
| 22 | sphere | 143.568 | 0.329 | air |  |
| 23 | sphere | 84.172 | 9.5 | SiO2 |  |
| 24 | sphere | 172.975 | 0.1 | air |  |
| 25 | sphere | 106.271 | 9.5 | SiO2 |  |
| 26 | sphere | 54.694 | 6.72 | air |  |
| 27 | sphere | 76.677 | 15.485 | SiO2 |  |
| 28 | sphere | 1558.617 | 5 | air |  |
| 29 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019. A mirror sends the light back into the material in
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
- The beam splitter is a glass block of 180 x 180 x 150 mm. The table is drawn straight: the flat
  mirror inside the block turns the light by 90 degrees in the machine.
- Field: the patent prints the heights of object and image in nm. They are in mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
