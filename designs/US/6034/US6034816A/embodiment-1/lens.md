# Real image zoom viewfinder of a camera

- lens: US6034816A/embodiment-1
- source: US6034816A
- example: Tables 1 to 3, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 2
- object: infinity
- half_field_deg: 26.46 to 15.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung with a real picture inside. Three plastic lenses form the picture;
two prisms, drawn as straight blocks of plastic, turn it upright, and the eyepiece shows it to the
eye. Five surfaces are aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.453 | 26.46 | 6.29 | 1 | 2.052 |
| 2 | 0.781 | 15.08 | 1.382 | 1.614 | 6.347 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.104 | 0.7 | 1.49176 / 57.4 | element 1 |
| 2 | 19.344 | d2 | air |  |
| 3 | 6.979 | 3.584 | 1.49176 / 57.4 | element 2 |
| 4 | -10.575 | d4 | air |  |
| 5 | -35.417 | 2 | 1.49176 / 57.4 | element 3 |
| 6 | -20.712 | d6 | air |  |
| 7 | infinity | 12 | 1.49176 / 57.4 | prism, drawn straight, element 4 |
| 8 | -6.667 | 1.551 | air | field lens |
| 9 | infinity | 23.62 | 1.49176 / 57.4 | prism, drawn straight |
| 10 | infinity | 1.916 | air |  |
| 11 | 11.096 | 4 | 1.49176 / 57.4 | element 5 |
| 12 | -42.211 | 18 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.2859028 | -2.242242E-04 | -0.00115744 | 5.369165E-04 | -7.075129E-05 |
| 4 | -7.449042 | 2.998090E-04 | 4.517975E-05 | 0 | 0 |
| 6 | 6.8062354 | 0 | 0 | 0 | 0 |
| 8 | -100 | 0 | 0 | 0 | 0 |
| 11 | -1.4730259 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | 0 | 1/m | 0.3 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of element 1 (-12.487), element 3 (97.088) and the eyepiece (18.320) and
  the printed length of 29.177 from surface 1 to the picture inside follow exactly from the table.
- Position 1 is wide angle and position 2 is tele. The middle position is left out: two of its
  three spaces are lost in the text of the patent.
- The angular magnifications of 0.453 and 0.781 are calculated from the table. The patent prints a
  range of 0.365 to 0.653. It does not follow from the table, although the light leaves parallel
  in both positions, as it should.
- The radii of surfaces 7, 9 and 10 are missing in the text. They are planes: only so the light
  leaves parallel in both positions. The text prints the index in the first line only; all parts
  have the same Abbe number and so the same plastic.
- The second embodiment is not in LensAtlas, because too many of its numbers are lost in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
