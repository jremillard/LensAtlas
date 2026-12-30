# Infrared channel of a reconnaissance camera, 1270 mm F/4, two mirrors and a relay

- lens: US6826358B2/table-2
- source: US6826358B2
- example: Table 2, the infrared channel
- type: telescope, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1270
- f_number: 4
- half_field_deg: 1.6
- wavelength_um: 4
- reading: AI

## Description

The infrared half of an aerial camera for 3 to 5 micrometers. A telescope with two mirrors feeds two
channels; a prism with a splitting face sends the infrared light one way and the visible light the
other way. A relay of seven lenses forms the image again on the cooled sensor, behind a cold stop in
the cooler. The camera turns around the flight axis and takes one frame after the other. By
Recon/Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 4 µm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives inches; all lengths here are inches times 25.4. The flat mirror in front of the
  field lens and the reflecting faces of the two prisms are laid out straight, so the radii of
  everything behind them that the patent prints after an odd number of mirrors have the other sign.

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter 317.5.
- Half field: 1.6 degrees.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -881.55662 | -288.20872 | mirror | primary mirror |
| 2 | conic | -454.91399 | 471.08872 | mirror | secondary mirror |
| 3 | sphere | 368.3 | 7.62 | CaF2 | field lens |
| 4 | sphere | infinity | 0.508 | air |  |
| 5 | sphere | infinity | 78.74 | CaF2 | prism that splits off the visible light, laid out straight |
| 6 | sphere | infinity | 15.875 | air |  |
| 7 | sphere | infinity | 124.46 | silicon | prism with a reflecting face, laid out straight |
| 8 | sphere | infinity | 2.54 | air |  |
| 9 | sphere | 133.00202 | 15.24 | silicon |  |
| 10 | sphere | 300.05782 | 32.00908 | air |  |
| 11 | sphere | -178.5239 | 8.89 | germanium |  |
| 12 | even asphere | 987.68197 | 11.17346 | air |  |
| 13 | sphere | -90.85072 | 8.89 | ZnS |  |
| 14 | sphere | -255.02616 | 1.62052 | air |  |
| 15 | sphere | -686.4223 | 15.24 | silicon |  |
| 16 | sphere | -130.13436 | 48.98644 | air |  |
| 17 | even asphere | 1258.0922 | 10.16 | ZnS |  |
| 18 | sphere | -257.77698 | 23.42642 | air |  |
| 19 | sphere | 57.08142 | 8.89 | ZnSe |  |
| 20 | sphere | 64.27978 | 6.86308 | air |  |
| 21 | sphere | 52.51958 | 12.7 | ZnS |  |
| 22 | sphere | 36.33724 | 15.6972 | air |  |
| 23 | sphere | infinity | 2.9972 | silicon | window of the cooler |
| 24 | sphere | infinity | 5.8166 | air |  |
| 25 | sphere | infinity | 30.6578 | air | stop, cold stop |
| 26 | sphere | infinity | 1.016 | silicon | filter |
| 27 | sphere | infinity | 54.102 | air |  |
| 28 | sphere | infinity |  |  | image |

Index at 4 µm: CaF2 1.40963, silicon 3.42541, germanium 4.02437, ZnS 2.25183, ZnSe 2.43314.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 0 | 0 | 0 | 0 |
| 2 | -3.928273 | 0 | 0 | 0 | 0 |
| 12 | 0 | 2.06879036E-07 | -3.7689133E-11 | 3.31107253E-15 | 0 |
| 17 | 0 | -3.91056018E-08 | -8.45973765E-12 | 2.72555565E-15 | -6.67969631E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1270 | mm | 5.08 | printed | table 1 of the specifications, 50.0 inches |
| bf | distance of the image from the last surface | object at infinity | 54.102 | mm | 0.3 | printed | table 2, 2.1300 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index: the patent prints only the names of the materials. Usual values at 4 µm and room
  temperature are taken. With them the focal length is 1269.8 mm and the image lies 0.06 mm from the
  printed place.
- The front mirror blocks the middle: the patent prints an obscuration of 4.8 inches (122 mm)
  across.
- Half field: half the diagonal of the printed field of 2.27 x 2.27 degrees.
- Entrance pupil diameter: printed as 12.5 inches.
- Table 1 of the patent, the visible channel, is not entered: its glasses are named only by melt
  numbers such as A2334/2, without an index.
- The table was read by an AI from the text of the patent and traced before it was taken.
