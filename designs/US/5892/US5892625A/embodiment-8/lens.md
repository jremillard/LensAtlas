# Relay for a rigid endoscope with a long lens made of water, 1:1, NA 0.0525

- lens: US5892625A/embodiment-8
- source: US5892625A
- example: Embodiment 8, in text.md
- type: relay
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.0525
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

- Object at a distance of 1.127 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.0525.
- Field: object heights up to 0.97.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.428 | 1 | 1.59501 / 30.62 |  |
| 2 | 2.87 | 28.573 | 1.33447 / 56.00 | filled with water |
| 3 | -3.575 | 1 | 1.59501 / 30.64 |  |
| 4 | -5.49 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.49 | 1 | 1.59501 / 30.64 | asphere |
| 7 | 3.575 | 28.573 | 1.33447 / 56.00 | filled with water |
| 8 | -2.87 | 1 | 1.59501 / 30.62 |  |
| 9 | -4.428 | 1.127 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | 0.114157 |
| 6 | 0.114157 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.127 | mm | 0.13 | printed | T_0,1, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent is one half, up to the aperture stop. The complete relay is this half, the
  stop and the same half turned round, as the text says. So the magnification is -1.
- The indexes are at the e line (546.1 nm). The text names e, C prime and F prime as the wavelengths
  of its plots, and 1.33447 is the index of water at the e line.
- Corrected misprint: the numerical aperture is printed as 0.525. The other embodiments have 0.0565
  to 0.065, and light at 0.525 would miss the lenses. 0.0525 is taken.
- The calculated image lies 0.065 mm from its place in the table, for a total length of 63.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
