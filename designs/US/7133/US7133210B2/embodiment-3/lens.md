# Viewfinder eyepiece with adjustable dioptres, 55.06 to 59.17 mm

- lens: US7133210B2/embodiment-3
- source: US7133210B2
- example: Embodiment 3, table 3 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.06 to 59.17
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a reflex camera, by Nikon. The eye looks through it and the pentaprism at the
focusing screen. The middle lens moves to fit the sight of the user, from -2 to +1 dioptres. The
patent lists the surfaces from the eye to the screen. From the patent "Eyepiece lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 6 mm
  for drawings.
- Field: not given in the text.
- Image: the focusing screen at the printed distance, the last thickness. Light from infinity is
  focused there only for an eye setting of 0 dioptres.

| position | d1 | d3 | d5 |
|---|---|---|---|
| 1 | 18 | 3.8 | 1.7 |
| 2 | 19 | 3 | 2.5 |
| 3 | 21 | 1.4 | 4.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop, pupil of the eye |
| 2 | -16.61312 | 5 | 1.491080 / 57.57 | asphere |
| 3 | -25 | d3 | air |  |
| 4 | 40.12 | 6.5 | 1.508710 / 56.4 |  |
| 5 | -18.3598 | d5 | air | asphere |
| 6 | -65 | 1.5 | 1.846660 / 23.8 |  |
| 7 | 133.93908 | 2 | air |  |
| 8 | infinity | 72.227 | 1.516800 / 64.1 | pentaprism |
| 9 | infinity | 4 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 2 | 1.9068 | 0 | 0 |
| 5 | -0.3724 | -8.9327E-09 | 9.49216E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 59.17 | mm | 0.237 | printed | table, fe |
| f_2 | focal length | position 2 | 57.71 | mm | 0.231 | printed | table, fe |
| f_3 | focal length | position 3 | 55.06 | mm | 0.22 | printed | table, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are for an eye setting of -2.06, -1 and 1.08 dioptres. With light that would
  meet at that distance behind the eye point, the picture lies on the printed screen within 0.3 mm.
- The head of the table of the aspheres leaves out C4. Both surfaces have only two terms, C6 and C8.
- The table was read by an AI from the text of the patent and traced before it was taken.
