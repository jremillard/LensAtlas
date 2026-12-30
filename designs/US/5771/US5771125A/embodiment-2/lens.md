# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6

- lens: US5771125A/embodiment-2
- source: US5771125A
- example: Example embodiment 2, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 24
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a beam
splitter to a concave mirror and back, and is then turned out of its way. The table is straight, so
the beam splitter has its glass thickness and the turn is not in the table. Lenses of fused silica
and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.4 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 90 from surface 1.
- Stop: surface 28.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 53, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -411.733 | 27 | SiO2 | L11 |
| 2 | sphere | 656.617 | 31.742 | air |  |
| 3 | sphere | -3741.142 | 32 | SiO2 | L12 |
| 4 | sphere | -354.176 | 0.503 | air |  |
| 5 | sphere | -764.495 | 25 | CaF2 | L13 |
| 6 | sphere | -984.019 | 16.283 | air |  |
| 7 | sphere | 944.33 | 35 | SiO2 | L14 |
| 8 | sphere | -311.518 | 130 | air |  |
| 9 | sphere | infinity | -70.051 | mirror | FM |
| 10 | sphere | -220.08 | -30 | SiO2 | L21 |
| 11 | sphere | -12028.477 | -6.273 | air |  |
| 12 | sphere | -792.911 | -25 | CaF2 | L22 |
| 13 | sphere | -182.584 | -21.779 | air |  |
| 14 | sphere | 637.333 | -15 | SiO2 | L23 |
| 15 | sphere | -192.509 | -30 | air |  |
| 16 | sphere | infinity | -85 | SiO2 |  |
| 17 | sphere | infinity | 85 | mirror | BS, partially reflecting surface S |
| 18 | sphere | infinity | 2 | air |  |
| 19 | sphere | infinity | 12 | CaF2 | PP1 |
| 20 | sphere | infinity | 10 | air |  |
| 21 | sphere | -667.9 | -10 | mirror | CM |
| 22 | sphere | infinity | -12 | SiO2 | PP1 |
| 23 | sphere | infinity | -2 | air |  |
| 24 | sphere | infinity | -170 | SiO2 | BS |
| 25 | sphere | infinity | -2 | air |  |
| 26 | sphere | infinity | -12 | SiO2 | PP2 |
| 27 | sphere | infinity | -20 | air |  |
| 28 | sphere | infinity | -30 | air | AS |
| 29 | sphere | 212.978 | -15 | SiO2 | L31 |
| 30 | sphere | 1823.089 | -0.5 | air |  |
| 31 | sphere | 1971.531 | -31.131 | CaF2 | L32 |
| 32 | sphere | 154.948 | -0.651 | air |  |
| 33 | sphere | 154.191 | -15 | SiO2 | L33 |
| 34 | sphere | -570.342 | -1.857 | air |  |
| 35 | sphere | -683.896 | -35.283 | CaF2 | L34 |
| 36 | sphere | 240.387 | -0.5 | air |  |
| 37 | sphere | -3549.019 | -23.137 | CaF2 | L35 |
| 38 | sphere | 372.821 | -0.5 | air |  |
| 39 | sphere | -250.881 | -28.475 | CaF2 | L36 |
| 40 | sphere | -5813.5 | -0.5 | air |  |
| 41 | sphere | -143.799 | -42.816 | CaF2 | L37 |
| 42 | sphere | -18731.56 | -1.471 | air |  |
| 43 | sphere | 5653.732 | -15 | SiO2 | L38 |
| 44 | sphere | -212.945 | -0.5 | air |  |
| 45 | sphere | -120.884 | -37.292 | CaF2 | L39 |
| 46 | sphere | -353.658 | -0.5 | air |  |
| 47 | sphere | -266.801 | -15.14 | SiO2 | L310 |
| 48 | sphere | -72.574 | -5.818 | air |  |
| 49 | sphere | -90.591 | -34.587 | CaF2 | L311 |
| 50 | sphere | -278.105 | -0.5 | air |  |
| 51 | sphere | -186.822 | -36.761 | SiO2 | L312 |
| 52 | sphere | -635.651 | -15 | air |  |
| 53 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | -15 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thickness 70.051 of surface 9 is printed without the minus sign of the light that
  runs back behind the flat mirror. The remark of the mirror stands one row too high in the text.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the largest height in the plots.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.08 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
