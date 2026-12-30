# Objective with strong coma for writing holograms at 363.8 nm

- lens: US5822091A/hypercomatic-objective
- source: US5822091A
- example: Table 2, in text.md
- type: other lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 0.25
- wavelength_um: 0.363789
- reading: AI

## Description

A lens that is bad on purpose. Beams of an ultraviolet laser, split by a grating at the stop, meet
behind it and write a pattern of tiny lenses into a plastic (lens arrays, parts for the eye). The
lens has so much coma that the beams cross on a round envelope and not in one point, so the angles
between the beams stay equal on a curved surface. The end of the lens stands in a liquid of the same
index as the last glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 363.79 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 150.
- Half field: 0.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air | stop |
| 2 | 374.4401 | 28 | 1.536445 |  |
| 3 | -311.61261 | 39.837372 | air |  |
| 4 | 63.84576 | 30.015398 | 1.536445 | asphere |
| 5 | 231.73257 | 0.1 | air |  |
| 6 | 58.24825 | 15.923614 | 1.536445 | asphere |
| 7 | 66.8169 | 0.1 | air |  |
| 8 | 19.56129 | 11.443147 | 1.523765 |  |
| 9 | 20 | 20 | 1.523765 |  |
| 10 | infinity | 0.0006139463 | 1.523765 | to the image, in glass |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 4 | -0.199721 | -3.13517E-12 |
| 6 | -0.133709 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_glass | focal length in the last glass |  | 63.4941 | mm | 0.254 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Proof for the table: light parallel to the axis meets within 0.001 mm, out to 60 mm from the axis.
  The coma appears only for tilted beams.
- Aperture: the patent prints a beam of 150 mm. Rays farther than about 61 mm from the axis miss
  surface 8, which is almost a half sphere.
- Image: the focus lies on the flat surface 10. The printed distances (1.0006 mm for the focus, 1.0
  mm for the image) are 1 mm larger. They seem to count the last 1 mm of glass twice.
- The focal length is the one in the last glass: 41.669 mm × 1.523765 = 63.494 mm.
- Surface 4: the sixth-order term is printed as "-313517E-11". It is taken as -0.313517E-11, like
  the other terms of the listing.
- The last glass (K10) and the liquid have the same index, so the image lies in the glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
