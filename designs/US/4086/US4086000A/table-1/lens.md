# Upright viewfinder of a movie camera, two glass or plastic lenses against color, table 1

- lens: US4086000A/table-1
- source: US4086000A
- example: Table 1, in text.md
- type: viewfinder
- elements: 7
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
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.785256 | 3.048 | 1.490 / 57.4 | asphere |
| 2 | -17.6276 | 36.1188 | air |  |
| 3 | 72.5678 | 3.556 | 1.518 / 59.0 |  |
| 4 | -40.9956 | 11.43 | air |  |
| 5 | 21.1328 | 4.318 | 1.490 / 57.4 |  |
| 6 | -27.4447 | 17.20342 | air | asphere |
| 7 | 119.9642 | 0.762 | 1.720 / 29.3 |  |
| 8 | 4.82092 | 0 | air |  |
| 9 | 4.82092 | 2.54 | 1.691 / 54.8 |  |
| 10 | infinity | 11.2522 | air |  |
| 11 | 19.84375 | 5.08 | 1.490 / 57.4 | asphere |
| 12 | -14.97584 | 35.1536 | air |  |
| 13 | 17.78 | 4.699 | 1.490 / 57.4 |  |
| 14 | -20.683982 | 18 | air | asphere |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.525593602368E-05 | 6.576070110514E-08 | -6.329163687244E-11 | -9.051859476681E-15 | -2.047382743771E-18 |
| 6 | 0 | 2.593509124026E-05 | -6.318260451347E-08 | -2.561430237158E-10 | -1.801617212611E-13 | -1.821255639083E-16 |
| 11 | 0 | -2.746068484263E-05 | -4.368632671364E-07 | -5.768500001192E-10 | -1.112748395008E-12 | -2.369748731157E-15 |
| 14 | 0 | 5.034458887815E-05 | -3.384278293813E-07 | 2.204539531282E-09 | 2.385498015205E-12 | 4.082049336042E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vertex_radius | vertex radius of surface 1, from the curvature K that is printed beside the radius |  | 56.7852 | mm | 0.227 | printed | table of the aspheric surfaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. They are multiplied by 25.4 here.
- Eye distance: not printed. 18 mm is a choice.
- The aspheric terms are printed for a formula with a root: Z = Zo + (A H^4 + B H^6 + C H^8) / (2 (1
  - K Zo)), with Zo on the sphere of curvature K. They are converted here to a sum of powers up to
  r^12.
- C of the first aspheric surface is garbled ("-41 10^1"). -0.10000 x 10^1 is taken from table 2,
  where the same surface is printed again.
- The table was tested by tracing: the light leaves with 0.7 dioptres and the picture is 1.23 times
  as large as with the naked eye. Neither is printed.
- Stop: the text says that the doublet stands substantially at the aperture stop, between the two
  erector lenses. So the front surface of the doublet is taken. Surface 15 is only the place of
  the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
