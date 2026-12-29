# Projection television lens with a tube with curved face, 45 inch screen, table 2

- lens: US4824224A/table-2
- source: US4824224A
- example: Tables 2A and 2B, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: plastic and glass, index only
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that enlarges the picture of a television tube of 4.5 inches about ten times onto a screen.
It has three plastic lenses and one glass lens. A liquid between the last lens and the tube cools
the tube. The inner side of the tube face is curved, so that the corners of the picture are sharp
too. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent has only one refractive index and does not name the wavelength. There are no Abbe
  numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 701 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: object heights up to 571.5.
- Image: surface 10, sphere with the radius -500.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.8549 | 7.0487 | 1.4936 | asphere |
| 2 | 102.395 | 18.75 | air | asphere |
| 3 | 72.8457 | 18.3 | 1.59096 |  |
| 4 | -115.364 | 22.778 | air |  |
| 5 | 918.5438 | 6.012 | 1.4936 | asphere |
| 6 | -119.1283 | 26.4 | air | asphere |
| 7 | -39.3277 | 3 | 1.4936 | asphere |
| 8 | -45 | 1.94 | 1.4578 | cooling liquid behind it |
| 9 | infinity | 12.7 | 1.5401 | face glass of the tube |
| 10 | -500 |  |  | image |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.95877 | -1.348E-06 | -3.3378E-09 | 2.4908E-12 | -5.4175E-16 |
| 2 | 0.96134 | -1.2618E-06 | -3.0485E-09 | 3.0558E-12 | -7.4994E-16 |
| 5 | -39658.1 | 1.541E-06 | -2.7466E-09 | 3.61997E-12 | 1.6381E-15 |
| 6 | -5.38827 | 1.1922E-06 | -5.1249E-10 | 2.2719E-12 | -1.0287E-15 |
| 7 | -0.008717 | -1.70619E-06 | 2.111E-09 | -6.6876E-13 | 2.0308E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | thickness of the face glass, the light has to come together at its back |  | 12.7 | mm | 1.1 | printed | Table 2A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the screen has a diagonal of 45 inches (1143 mm), so the largest object height is 571.5 mm.
  The patent rounds it to 600 mm in the table (aperture radius of the screen).
- The paraxial image lies about 0.7 to 0.9 mm behind the phosphor. Rays at larger apertures come
  together in front of it, as usual for such a fast lens with spherical aberration.
- The image surface P1 has aspheric terms besides its radius of -500 mm: A4 -1.2329e-6, A6
  5.9393e-10, A8 -0.97263e-13, A10 0.046157e-16.
- The screen of 45 inches and the tube of 4.5 inches are printed as a magnification of 10. The table
  gives 9.2 to 9.1 on the axis.
- Table 2B has 10^-10 above the column AE, Table 1B has 10^-9. Lenses that both tables share have
  the same values that way.
- The table was read by an AI from the text of the patent and traced before it was taken.
