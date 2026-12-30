# Projection lens with prism, 6 elements, 14.65 mm

- lens: US8422140B2/embodiment-2
- source: US8422140B2
- example: Embodiment 2, Tables 3 and 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.6528
- f_number: not given
- half_field_deg: 18.87
- wavelength_um: 0.5876
- reading: AI

## Description

A short projection lens by Young Optics, traced from the screen to the light valve. A field lens
stands on the prism that turns the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.86391 | 1.025252 | 1.631919 / 23.416119 | element 1, asphere |
| 2 | -689.257 | 1.492788 | air | asphere |
| 3 | 11.19915 | 2.086614 | 1.631919 / 23.416119 | element 2, asphere |
| 4 | -13.5853 | 0.1 | air | asphere |
| 5 | infinity | 1.934463 | air | stop |
| 6 | 7.998142 | 2.300996 | 1.696797 / 55.532241 | element 3 |
| 7 | infinity | 1.977376 | air |  |
| 8 | -5.60998 | 0.802241 | 1.631919 / 23.416119 | element 4, asphere |
| 9 | 7.924034 | 1.457995 | air | asphere |
| 10 | 9.019158 | 2.25586 | 1.53116 / 56.043828 | element 5, asphere |
| 11 | -10.7965 | 4.669186 | air | asphere |
| 12 | infinity | 7.11 | 1.5168 / 64.167336 | prism |
| 13 | infinity | 1.810764 | 1.834 / 37.160487 | element 6 |
| 14 | -20 | 0.93 | air |  |
| 15 | infinity | 0.7 | 1.5168 / 64.167336 | cover glass |
| 16 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.0530913E-03 | -1.5920095E-04 | 4.7280986E-06 |
| 2 | 0 | 2.061639E-03 | -4.5013781E-05 | -1.2663751E-06 |
| 3 | 0 | -9.9806925E-04 | 6.2560531E-05 | -1.6276408E-06 |
| 4 | 0 | -6.0172442E-05 | 2.4011426E-06 | 1.0402148E-06 |
| 8 | 0 | 4.1672569E-03 | -1.460624E-04 | 4.8944417E-06 |
| 9 | 0 | 1.3244566E-04 | 8.0055984E-05 | -5.3911115E-06 |
| 10 | 0 | -2.0141598E-03 | 8.4342348E-05 | -1.3507511E-06 |
| 11 | 0 | 3.9434018E-04 | -1.8953493E-05 | 1.531376E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.6528 | mm | 0.0586 | printed | lens table of Embodiment 2, Tables 3 and 2 in text.md |
| im | paraxial image distance from the last surface |  | 0.71 | mm | 0.4 | printed | last thickness; the paraxial place for a screen at infinity |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. The file has the screen at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
