# Eye viewing device for the retina, illumination system

- lens: US6637882B1/table-1
- source: US6637882B1
- example: Tables 1 and 2 in text.md
- type: illumination system
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The illumination path of a hand-held ophthalmoscope by Welch Allyn. A condenser lens and the
objective lens send the light of a small filament over a tiny mirror into the eye. A blurred image
of the filament lies on or near the cornea.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent names only the
  materials for the plastics and gives a six-digit code for the glass (523586). Used here: acrylic
  1.4917, polarizer 1.5.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.656 from surface 1.
- Stop: surface 9, the mirror.
- Aperture: 2.7 mm diameter at the stop.
- Field: object heights up to 0.381.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.523 / 58.6 | filter or window |
| 2 | infinity | 6.12 | air |  |
| 3 | infinity | 1 | 1.523 / 58.6 | filter or window |
| 4 | infinity | 4.8 | air |  |
| 5 | 10.213177 | 6 | 1.4917 | condenser lens, acrylic, asphere |
| 6 | -11.362687 | 24.63 | air | asphere |
| 7 | infinity | 0.28 | 1.5 | polarizer |
| 8 | infinity | 12.62 | air |  |
| 9 | infinity | 46.6 | air | small mirror, tilted, drawn straight |
| 10 | -46.5 | 9.5 | 1.4917 | objective lens, acrylic |
| 11 | -8.509 | 26.5 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.224406 | 0 | 0 | 0 | 0 |
| 6 | -2.037497 | 0 | 0 | 0 | 0 |
| 11 | -2.42796 | -2.46E-04 | 5.3906E-07 | 5.1989E-09 | -2.8038E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | the light is meant to be blurred there | 26.5 | mm | 4.5 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filament is not meant to be sharp on the cornea: "onto or near". The paraxial image lies 30.2
  mm behind the lens, steeper rays meet at 21 to 29 mm.
- The mirror stands at a small angle (3.8 degrees between the axes). It is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
