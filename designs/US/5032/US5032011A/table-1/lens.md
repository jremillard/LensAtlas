# Microscope condenser with a ball lens, 2 elements, NA 0.8

- lens: US5032011A/table-1
- source: US5032011A
- example: Table I, FIG. 1, in text.md
- type: microscope condenser
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.8
- wavelength_um: 0.58756
- reading: AI

## Description

A very simple condenser that lights the specimen of a microscope, by Carl Zeiss. The front lens is a
full glass ball that drops into its mount and needs no centering. A weak plano-convex lens below the
aperture diaphragm helps to image the field diaphragm into the specimen. For objectives up to 100x.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The table runs from the specimen to the lamp, against the light.

## System

- Object at a distance of 0.4 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.8.
- Field: not given in the text.
- Image plane: the field diaphragm at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.67 | 27.34 | 1.60738 / 56.45 | element 1, a full glass ball |
| 2 | -13.67 | 2 | air |  |
| 3 | infinity | 16 | air | aperture diaphragm |
| 4 | infinity | 4.5 | 1.60738 / 56.45 | element 2, can be swung out |
| 5 | -30 | 100 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance | from the last surface | 100 | mm | 0.5 | printed | Table I, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints r2 as infinity and r3 as 30.00 without a sign. The flat side faces the ball, and
  the second side bulges towards the lamp. With that the specimen is imaged 99.8 mm behind the lens;
  the field diaphragm stands at 100 mm.
- A ball has strong spherical aberration. A ray with the full aperture of 0.8 crosses the axis 52 mm
  in front of the field diaphragm. A condenser does not need to be sharp.
- Table II is a second setting of the same condenser, without element 2 and with the ball 2.1 mm
  from the specimen, for an aperture of 0.45. There the field diaphragm stands 119.5 mm behind the
  aperture diaphragm. It is not imaged sharply, so nothing can be compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
