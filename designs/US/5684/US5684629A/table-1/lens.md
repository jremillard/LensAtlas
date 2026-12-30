# Relay module of a disposable endoscope, plastic lenses on glass rods, 1:1, second version

- lens: US5684629A/table-1
- source: US5684629A
- example: Table 1, in text.md
- type: relay
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

One relay module of a disposable endoscope with plastic lenses. Two equal halves face each other. In
each half a glass rod with flat ends carries a plastic field lens on one end and a plastic doublet
on the other. The plastic parts are molded, and the plain rod keeps the picture bright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number as printed.

## System

- Object at a distance of 3 from surface 1.
- Stop: 0.5 behind surface 5, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.615 | 3 | 1.492 / 57.4 | acrylic |
| 2 | infinity | 44 | 1.648 / 33.9 | SF2 |
| 3 | infinity | 3 | 1.492 / 57.4 | acrylic |
| 4 | -10.86 | 1 | 1.590 / 30.9 | polystyrene |
| 5 | -15.77 | 1 | air |  |
| 6 | 15.77 | 1 | 1.590 / 30.9 | polystyrene |
| 7 | 10.86 | 3 | 1.492 / 57.4 | acrylic |
| 8 | infinity | 44 | 1.648 / 33.9 | SF2 |
| 9 | infinity | 3 | 1.492 / 57.4 | acrylic |
| 10 | -13.615 | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 3 | mm | 1 | printed | space in front of the image plane |
| m | magnification |  | -1 |  | 0.02 | printed | identical halves |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected misprint: the distances to the object and image planes are printed as 1.0. With 1.0 in
  front the image is 5.05 behind the last surface. With 3.0 in front it is 3.09 behind, and the
  module is symmetric. The very similar module of US5412504A has 3.0 too.
- The distances and indexes are rounded (indexes to three decimals). That moves the paraxial image
  by some tenths of a mm on a module about 106 mm long. The printed tolerance of each rod alone is
  0.1 mm.
- The stop is not in the table. The halves are equal, so the pupil lies between them.
- The table was read by an AI from the text of the patent and traced before it was taken.
