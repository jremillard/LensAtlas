# Upright viewfinder of a movie camera, two glass or plastic lenses against color, table 5

- lens: US4086000A/table-5
- source: US4086000A
- example: Table 5, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The part of a movie camera finder behind the zoom lens, by Bell & Howell. Light from the front part
of the zoom lens comes in parallel. The finder forms two pictures one after the other, so the scene
stands upright. A pair of small lenses without power sits near the stop and takes away the color
errors of the plastic lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.46098 | 3.048 | 1.490 / 57.4 | asphere |
| 2 | -15.410434 | 35.6108 | air | asphere |
| 3 | 20.4978 | 3.048 | 1.490 / 57.4 | asphere |
| 4 | -20.4978 | 19.1008 | air | asphere |
| 5 | 127 | 0.762 | 1.592 / 30.4 |  |
| 6 | 4.47802 | 0.127 | air |  |
| 7 | 4.47802 | 2.54 | 1.490 / 57.4 |  |
| 8 | -32.151828 | 19.05 | air | asphere |
| 9 | 24.497284 | 2.794 | 1.490 / 57.4 | asphere |
| 10 | -24.497284 | 42.0497 | air | asphere |
| 11 | 17.9578 | 2.794 | 1.490 / 57.4 | asphere |
| 12 | -17.9578 | 18 | air | asphere |
| 13 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.051187204737E-05 | -6.382117888234E-08 | -2.002405588688E-10 | -6.98066450289E-13 | -2.555234615607E-15 |
| 2 | 0 | 3.051187204737E-05 | 6.424053057213E-08 | 2.028806571643E-10 | 7.119174813235E-13 | 2.623058465321E-15 |
| 3 | 0 | -1.235730817918E-05 | -1.470548590897E-08 | -2.624980853637E-11 | -5.20631440585E-14 | -1.084236295962E-16 |
| 4 | 0 | 1.235730817918E-05 | 1.470548590897E-08 | 2.624980853637E-11 | 5.20631440585E-14 | 1.084236295962E-16 |
| 8 | 0 | -1.505760885538E-04 | 1.00952709638E-05 | 5.649355340926E-06 | 2.733655915272E-09 | 1.983606975309E-12 |
| 9 | 0 | -6.102374409473E-06 | -5.084321214554E-09 | -6.354163267817E-12 | -8.823507303744E-15 | -1.286510776489E-17 |
| 10 | 0 | 6.102374409473E-06 | 5.084321214554E-09 | 6.354163267817E-12 | 8.823507303744E-15 | 1.286510776489E-17 |
| 11 | 0 | -2.059551363197E-05 | -3.193275366738E-08 | -7.426622916548E-11 | -1.919127667093E-13 | -5.207216787749E-16 |
| 12 | 0 | 2.059551363197E-05 | 3.193275366738E-08 | 7.426622916548E-11 | 1.919127667093E-13 | 5.207216787749E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vertex_radius | vertex radius of surface 1, from the curvature K that is printed beside the radius |  | 15.461 | mm | 0.0618 | printed | table of the aspheric surfaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. They are multiplied by 25.4 here.
- Eye distance: not printed. 18 mm is a choice.
- The aspheric terms are printed for a formula with a root: Z = Zo + (A H^4 + B H^6 + C H^8) / (2 (1
  - K Zo)), with Zo on the sphere of curvature K. They are converted here to a sum of powers up to
  r^12.
- R_6 is printed without its minus sign (tables 1 and 3 have it, "minus" is a hollow face). With the
  plus sign the two lenses in the middle would not be a pair without power and no clear picture is
  formed.
- The table was tested by tracing: the light leaves with -1.6 dioptres and the picture is 0.99 times
  as large as with the naked eye. Neither is printed.
- Stop: the text says that the doublet stands substantially at the aperture stop, between the two
  erector lenses. So the front surface of the doublet is taken. Surface 13 is only the place of
  the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
