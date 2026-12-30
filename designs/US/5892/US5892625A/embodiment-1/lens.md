# Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.0625

- lens: US5892625A/embodiment-1
- source: US5892625A
- example: Embodiment 1, in text.md
- type: relay
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.0625
- object_field_mm: 1.06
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

- Object at a distance of 0.613 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.0625.
- Field: object heights up to 1.06.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.731 | 1.038 | 1.58175 / 41.32 |  |
| 2 | -10.735 | 28.471 | 1.58291 / 28.81 | filled with liquid |
| 3 | 21.684 | 0.957 | 1.60786 / 50.11 |  |
| 4 | -12.35 | 0.717 | air | asphere |
| 5 | infinity | 0.717 | air | stop |
| 6 | 12.35 | 0.957 | 1.60786 / 50.11 | asphere |
| 7 | -21.684 | 28.471 | 1.58291 / 28.81 | filled with liquid |
| 8 | 10.735 | 1.038 | 1.58175 / 41.32 |  |
| 9 | -11.731 | 0.613 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.494443 |
| 6 | -0.494443 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 0.613 | mm | 0.13 | printed | T_0,1, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent is one half, up to the aperture stop. The complete relay is this half, the
  stop and the same half turned round, as the text says. So the magnification is -1.
- The indexes are at the e line (546.1 nm). The text names e, C prime and F prime as the wavelengths
  of its plots, and 1.33447 is the index of water at the e line.
- Corrected misprint: the object distance T_0,1 is printed as 0.013. The distances then add up to
  31.196, but the printed half track is 31.80. With 0.613 the sum is 31.796, and the image falls
  within 0.02 of the place that the symmetry asks for.
- The calculated image lies 0.018 mm from its place in the table, for a total length of 63.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
