# Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.06

- lens: US5892625A/embodiment-11
- source: US5892625A
- example: Embodiment 11, in text.md
- type: relay
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.06
- object_field_mm: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

Several relays like this one carry the picture through the tube of a rigid endoscope. The long rod
between the lenses is not glass but a clear liquid in a thin sleeve, closed by a small lens at each
end. That is cheap enough for an instrument that is used once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 1.524 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.06.
- Field: object heights up to 1.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.984 | 1 | 1.64514 / 57.70 |  |
| 2 | -5.048 | 0.895 | 1.65569 / 44.64 |  |
| 3 | infinity | 26.387 | 1.40939 / 68.39 | filled with liquid |
| 4 | infinity | 0.895 | 1.65569 / 44.64 |  |
| 5 | 5.048 | 1 | 1.64514 / 57.70 |  |
| 6 | -13.984 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 13.984 | 1 | 1.64514 / 57.70 |  |
| 9 | -5.048 | 0.895 | 1.65569 / 44.64 |  |
| 10 | infinity | 26.387 | 1.40939 / 68.39 | filled with liquid |
| 11 | infinity | 0.895 | 1.65569 / 44.64 |  |
| 12 | 5.048 | 1 | 1.64514 / 57.70 |  |
| 13 | -13.984 | 1.524 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.524 | mm | 0.13 | printed | T_0,1, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent is one half, up to the aperture stop. The complete relay is this half, the
  stop and the same half turned round, as the text says. So the magnification is -1.
- The indexes are at the e line (546.1 nm). The text names e, C prime and F prime as the wavelengths
  of its plots, and 1.33447 is the index of water at the e line.
- The calculated image lies 0.003 mm from its place in the table, for a total length of 63.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
