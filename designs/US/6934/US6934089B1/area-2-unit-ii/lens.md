# Fingerprint reader objective, 20 x 25 mm

- lens: US6934089B1/area-2-unit-ii
- source: US6934089B1
- example: Print area 20 x 25 mm (Table 1) with unit II (Table 2)
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A simple objective of three lenses that images a finger on a glass prism onto a camera chip, for a
print area of 20 x 25 mm. The first lens sits on the prism and makes the light from all points
almost parallel to the axis; the other two form a small block around a pinhole stop. All three could
be molded from polystyrene. From Guardware Systems.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 588 nm.

## System

- Object: not given in the text. With an object at infinity the light comes from the side of the
  finger.
- Stop: surface 5.
- Aperture: 1.4 mm diameter at the stop.
- Field: not given in the text.
- Image plane: not given in the text.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.59 | lens 1, cemented to the prism |
| 2 | -34.52 | 53.6 | air |  |
| 3 | 5.01 | 3.51 | 1.59 | lens 2 |
| 4 | 10.63 | 1.08 | air |  |
| 5 | infinity | 5.59 | air | stop |
| 6 | 13.75 | 2 | 1.59 | lens 3 |
| 7 | infinity |  | air |  |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length of lens 1 | surfaces 1 to 2 | 58.5 | mm | 0.234 | printed | Table 1 |
| f_2 | focal length of lens 2 | surfaces 3 to 4 | 13.0 | mm | 0.06 | printed | Table 2 |
| f_3 | focal length of lens 3 | surfaces 6 to 7 | 23.3 | mm | 0.0932 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances from the finger to the first lens and from the last lens to the chip are not
  printed. The tables give the parts of the lens only.
- The space e_4 is taken as the distance between lens 2 and lens 3, with the stop inside it at the
  distance b from lens 2.
- The wavelength is not printed; the index 1.59 is given as that of SK5 or polystyrene.
- The table was read by an AI from the text of the patent and traced before it was taken.
