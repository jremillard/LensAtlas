# Afocal telescope for a thermal imager, 7 times, germanium

- lens: US4398786A/telescope
- source: US4398786A
- example: Table I, in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 23.15
- wavelength_um: 10
- reading: AI

## Description

A telescope of 7 times for heat radiation of 8.5 to 11.5 um, by Barr & Stroud. It stands in front of
the scanner of a thermal imager. The table runs from the scanner to the far scene, against the
light: first the three lenses of the eyepiece, then the picture, then the objective. From the patent
"Collimation lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is for 10 um at 20 °C, from table III.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 15.5.
- Half field: 23.15 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 46.63 | air | stop |
| 2 | -254.02 | 8.05 | 4.003 / 1182 |  |
| 3 | -117.35 | 30.3 | air |  |
| 4 | 54.61 | 22.91 | 4.003 / 1182 |  |
| 5 | 38.1 | 12.92 | air |  |
| 6 | 113.54 | 3.5 | 2.407 / 77 | graticule may be on the flat back |
| 7 | infinity | 113.02 | air |  |
| 8 | -42.57 | 5.09 | 4.003 / 1182 |  |
| 9 | -49.89 | 0.005 | air |  |
| 10 | 262.13 | 7.39 | 2.492 / 152 |  |
| 11 | 201.68 | 104.36 | air |  |
| 12 | -228.09 | 12 | 4.003 / 1182 |  |
| 13 | -169.06 |  | air |  |

Materials are index / V-value for 8.5 to 11.5 um. 4.003 is germanium, 2.407 zinc selenide, 2.492 the
glass BS1 (As/Se/Ge).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 7 |  | 0.14 | printed | text |
| f_eyepiece | focal length of surfaces 2 to 7 |  | 45.5 | mm | 0.2 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints a maximum field angle of 46.3 degrees at the pupil. It is taken as the
  full angle.
- Light starts at the small pupil here, as in the table. In use it comes from the other side.
- The table was read by an AI from the text of the patent and traced before it was taken.
