# Microscope objective, 10 elements, 6.58 mm, NA 0.8

- lens: US7782539B2/table-a-glycerine
- source: US7782539B2
- example: Table A with glycerine
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.58
- numerical_aperture: 0.8
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by Carl Zeiss MicroImaging GmbH from the patent "Immersion microscope
objective". It has 10 elements with spherical surfaces only. The focal length is 6.58 mm, the
numerical aperture on the side of the specimen 0.8. The table gives 2 positions. The printed
magnification is 25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.36.
- Specimen at the printed distance, the last thickness.

| position | focal length | A0 | A1 | A2 | CG |
|---|---|---|---|---|---|
| 1 | 6.58 | 0.769 | 0.495 | 5.16 | 0 |
| 2 | 6.58 | 0.6 | 0.521 | 5.106 | 0.17 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3918 | 2.83 | 1.597 / 35 | element 1, patent surface 18 |
| 2 | 6.5879 | 4.2 | air | patent surface 17 |
| 3 | -6.8786 | 7 | 1.82 / 46.4 | element 2, patent surface 16 |
| 4 | -10.145 | 0.356 | air | patent surface 15 |
| 5 | 175.29 | 1.1 | 1.617 / 44.3 | element 3, patent surface 14 |
| 6 | 7.6076 | 5.8 | 1.53 / 76.6 | element 4, patent surface 13 |
| 7 | -24.057 | 0.1 | air | patent surface 12 |
| 8 | 14.227 | 5 | 1.53 / 76.6 | element 5, patent surface 11 |
| 9 | -8.9125 | 1.1 | 1.641 / 42.2 | element 6, patent surface 10 |
| 10 | 34.475 | 2.3 | air | patent surface 9 |
| 11 | -10.292 | 4.5 | 1.551 / 45.5 | element 7, patent surface 8 |
| 12 | -10.145 | A2 | air | patent surface 7 |
| 13 | 10.984 | 2 | 1.53 / 76.6 | element 8, patent surface 6 |
| 14 | -43.401 | A1 | air | patent surface 5 |
| 15 | 5.233 | 4.99 | 1.888 / 40.5 | element 9, patent surface 4 |
| 16 | 1.3725 | 0.5 | 1.489 / 70.2 | element 10, patent surface 3 |
| 17 | infinity | A0 | 1.4746 / 58 | patent surface 2, glycerine |
| 18 | infinity | CG | 1.525 / 59.2 | patent surface 1, cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.58 | mm | 0.0263 | printed | printed magnification 25.0 with the tube lens of 164.5 mm |
| f_2 | focal length | position 2 | 6.58 | mm | 0.0263 | printed | printed magnification 25.0 with the tube lens of 164.5 mm |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has one table for three immersion liquids. The distances A0, A1 and A2 depend on the
  liquid. The values here are those for glycerine. Position 1 is without a cover glass, position 2
  with one of 0.17 mm.
- The numerical aperture of 0.8 only sets the aperture. No expected value depends on it.
- The patent names the immersion liquid and prints no index for it. The values here are usual ones.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The rear diaphragm of the patent closes the objective behind the space A7 = 0.150. The light goes
  the other way here, so it stands in front of surface 1.
- The patent prints a field number of 18 and an imaging scale of 25.0, so the field on the specimen
  has a radius of 9 / 25.0 = 0.36 mm.
