# Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.058

- lens: US5892625A/embodiment-4
- source: US5892625A
- example: Embodiment 4, in text.md
- type: relay
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.058
- object_field_mm: 0.97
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.009 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.058.
- Field: object heights up to 0.97.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.446 | 0.983 | 1.4938 / 57.75 | asphere |
| 2 | -32.398 | 29.742 | 1.5827 / 30.14 | filled with liquid |
| 3 | 32.398 | 0.983 | 1.4938 / 57.75 |  |
| 4 | -9.446 | 0.084 | air | asphere |
| 5 | infinity | 0.084 | air | stop |
| 6 | 9.446 | 0.983 | 1.4938 / 57.75 | asphere |
| 7 | -32.398 | 29.742 | 1.5827 / 30.14 | filled with liquid |
| 8 | 32.398 | 0.983 | 1.4938 / 57.75 |  |
| 9 | -9.446 | 0.009 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.45048 |
| 4 | -0.45048 |
| 6 | -0.45048 |
| 9 | -0.45048 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 0.009 | mm | 0.13 | printed | T_0,1, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent is one half, up to the aperture stop. The complete relay is this half, the
  stop and the same half turned round, as the text says. So the magnification is -1.
- The indexes are at the e line (546.1 nm). The text names e, C prime and F prime as the wavelengths
  of its plots, and 1.33447 is the index of water at the e line.
- The calculated image lies 0.001 mm from its place in the table, for a total length of 63.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
