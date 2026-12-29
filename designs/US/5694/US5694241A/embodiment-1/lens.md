# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6

- lens: US5694241A/embodiment-1
- source: US5694241A
- example: First embodiment, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a beam
splitter to a concave mirror and back, and is then turned out of its way. The table is straight, so
the beam splitter has its glass thickness and the turn is not in the table. An image is made in
between. All lenses are of fused silica and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.4 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 79.857 from surface 1.
- Stop: surface 32.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 51, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -311.138 | 27 | SiO2 |  |
| 2 | sphere | -271.921 | 0.5 | air |  |
| 3 | sphere | 237.26 | 30 | CaF2 |  |
| 4 | sphere | 610.698 | 117.712 | air |  |
| 5 | sphere | infinity | 170 | SiO2 |  |
| 6 | sphere | infinity | 314.541 | air |  |
| 7 | sphere | -201.381 | 20 | SiO2 |  |
| 8 | sphere | -994.854 | 94.34 | air |  |
| 9 | sphere | -381.239 | -94.34 | mirror | concave mirror |
| 10 | sphere | -994.854 | -20 | SiO2 |  |
| 11 | sphere | -201.381 | -314.541 | air |  |
| 12 | sphere | infinity | -170 | SiO2 |  |
| 13 | sphere | infinity | -2.218 | air |  |
| 14 | sphere | -1206.774 | -35 | CaF2 |  |
| 15 | sphere | 297.899 | -5 | air |  |
| 16 | sphere | 285.664 | -20 | SiO2 |  |
| 17 | sphere | 375.528 | -44.302 | air |  |
| 18 | sphere | -378.397 | -15 | SiO2 |  |
| 19 | sphere | -282.214 | -134.601 | air |  |
| 20 | sphere | -516.078 | -20 | SiO2 |  |
| 21 | sphere | -371.665 | -5 | air |  |
| 22 | sphere | -585.552 | -30 | CaF2 |  |
| 23 | sphere | 627.032 | -562.158 | air |  |
| 24 | sphere | -2779.3 | -45.6 | CaF2 |  |
| 25 | sphere | 298.39 | -12 | air |  |
| 26 | sphere | 263.463 | -17.1 | SiO2 |  |
| 27 | sphere | 369.388 | -0.57 | air |  |
| 28 | sphere | -477.301 | -45.6 | SiO2 |  |
| 29 | sphere | -3437.574 | -20 | air |  |
| 30 | sphere | 443.088 | -29.667 | SiO2 |  |
| 31 | sphere | -8075.675 | -276.226 | air |  |
| 32 | sphere | infinity | -47.749 | air | stop |
| 33 | sphere | 1076.2 | -39.937 | SiO2 |  |
| 34 | sphere | 458.143 | -1.14 | air |  |
| 35 | sphere | -337.836 | -39.9 | CaF2 |  |
| 36 | sphere | 1801.6 | -0.57 | air |  |
| 37 | sphere | -290.085 | -40 | CaF2 |  |
| 38 | sphere | 28919.47 | -9.6 | air |  |
| 39 | sphere | 801.91 | -19 | SiO2 |  |
| 40 | sphere | -321.339 | -0.57 | air |  |
| 41 | sphere | -156.673 | -47.5 | CaF2 |  |
| 42 | sphere | 2500 | -1.14 | air |  |
| 43 | sphere | 2000 | -19 | SiO2 |  |
| 44 | sphere | -136.158 | -11 | air |  |
| 45 | sphere | -198.569 | -30 | SiO2 |  |
| 46 | sphere | -11265.58 | -0.57 | air |  |
| 47 | sphere | -175.348 | -57 | SiO2 |  |
| 48 | sphere | -113.028 | -4 | air |  |
| 49 | sphere | -100.548 | -68.4 | SiO2 |  |
| 50 | sphere | -5285.724 | -15.333 | air |  |
| 51 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | -15.333 | mm | 0.061 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out the flat mirror that only turns the light, since it does not matter for the
  design.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 30.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
