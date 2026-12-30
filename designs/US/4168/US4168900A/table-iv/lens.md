# Rod lens pair for a copier with an upright picture

- lens: US4168900A/table-iv
- source: US4168900A
- example: Table IV, in text.md
- type: copying lens
- elements: 2
- surfaces: sphere
- materials: acrylic-like plastic, one index
- configurations: 1
- object: finite
- magnification: 1
- numerical_aperture: 0.05
- wavelength_um: 0.5876
- reading: AI

## Description

A pair of thick plastic lenses by Minolta that throws an upright picture of a page onto the drum of
a copier. The first lens makes a small upside down picture inside, the second one turns it upright.
Rows of such pairs side by side cover the width of the page over a very short distance.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.05.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2 | 14 | 1.569 |  |
| 2 | -4.2 | 1.9 | air |  |
| 3 | infinity | 1.9 | air | stop |
| 4 | 4.2 | 14 | 1.569 |  |
| 5 | -4.2 | 20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, close to the axis |  | 20 | mm | 1.5 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis is not sharp at one point: rays close to the axis meet 21.38 mm behind the
  lens, those at NA 0.04 at 19.3 mm. The printed distance lies between, as the text says for F/10.
- Magnification: +1.063 close to the axis; the picture is upright at about its natural size, as the
  text wants it.
- The copier uses many such pairs side by side. Only one is described.
- The text also gives a pair that makes the picture smaller (Table V). It is left out: the text says
  50 percent, the table gives 74 percent.
- Abbe number: not printed in this table. Table II has 56.1 for the same index.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text says that the lens is stopped down to a cone of about F/10 at the object and
  the image, so 1 / (2 x 10) = 0.05. The lenses are 2 mm wide.
