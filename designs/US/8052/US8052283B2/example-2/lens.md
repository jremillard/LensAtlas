# Oblique projection system with two mirrors, 109.6 times

- lens: US8052283B2/example-2
- source: US8052283B2
- example: Example 2, construction data in text.md
- type: projection lens, mirrors and lenses
- elements: 8
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.00 in y, 2.97 in x at the display
- magnification: 109.6
- wavelength_um: 0.5876
- reading: AI

## Description

Projection optics for a very thin rear projection set. A lens group, a concave and a convex mirror
throw the picture of a small display obliquely onto the screen. A real picture lies between the
lenses and the concave mirror. All surfaces have one common axis. By Konica Minolta Opto, Inc., from
the patent "Oblique projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and directions that the patent gives for every surface in one
  common frame.
- The y axis is the Y axis of the patent, the x axis its Z axis. A radius is positive if its center
  lies on the far side as seen from the display, also for the mirror that the light meets on its way
  back.

## System

- Object at a distance of 37.8271 from surface 1.
- Stop: surface 1.
- Aperture: 13.0566 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 5.4), (0, 1.2455), (0, 9.5545), (5.5393, 1.2455),
  (5.5393, 9.5545).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 27.647 | 14.7274 | 1.80295 / 23.48 | element 1, asphere |
| 2 | even asphere | -29.2732 | 0.542593 | air | asphere |
| 3 | sphere | -40.2437 | 2 | 1.84549 / 28.46 | element 2 |
| 4 | sphere | 17.6483 | 8.8 | 1.67867 / 54.55 | cemented, element 3 |
| 5 | sphere | -12.4449 | 2 | 1.80135 / 25.36 | cemented, element 4 |
| 6 | sphere | 47.0226 | 1.86375 | air |  |
| 7 | sphere | 97.0825 | 4.76835 | 1.4967 / 69.11 | element 5 |
| 8 | sphere | -34.7236 | 19.1086 | air |  |
| 9 | sphere | -134.7347 | 7.33401 | 1.8081 / 22.84 | element 6 |
| 10 | sphere | -38.5517 | 4.68728 | air |  |
| 11 | sphere | 37.9138 | 13.9981 | 1.49156 / 69.84 | element 7 |
| 12 | sphere | -330.7797 | 4.88005 | air |  |
| 13 | sphere | -41.5429 | 10.6562 | 1.5305 / 55.72 | element 8 |
| 14 | even asphere | 28.08 | 3.56182 | air | asphere |
| 15 | even asphere | 41.0039 | 2 | 1.5305 / 55.72 | element 9, asphere |
| 16 | even asphere | 25.9934 | 178.427497 | air | asphere |
| 17 | even asphere | -109.0973 | -163.4275 | mirror | concave mirror, asphere |
| 18 | even asphere | -132.0255 | 360 | mirror | convex mirror, asphere |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.532446E-08 | 8.598339E-09 | -1.32079E-10 | 1.071167E-12 |
| 2 | 0 | 1.440554E-05 | 1.597719E-08 | -3.850037E-10 | 2.263559E-12 |
| 14 | 0 | 2.867391E-06 | -4.067451E-08 | -5.68159E-11 | 4.114116E-14 |
| 15 | 0 | 3.310382E-05 | -1.271781E-07 | 2.635338E-10 | -3.736818E-13 |
| 16 | 0 | 1.060042E-05 | -9.470724E-08 | 2.295399E-10 | -2.860392E-13 |
| 17 | 0 | 1.426264E-07 | 7.96581E-12 | -1.168042E-15 | 1.13786E-19 |
| 18 | 0 | 3.644568E-07 | -4.720891E-12 | -2.913802E-15 | 2.473791E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 19 | 0 | 589.82659 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height y of the picture on the screen | middle of the stop, object point (0, 9.5545) | 455.3 | mm | 1.5 | printed | magnification in the text times the half height of the display |
| x | width x of the picture on the screen | middle of the stop, object point (5.5393, 5.4) | 607.1 | mm | 1.5 | printed | magnification in the text times the half width of the display |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 14, the rear face of element 8, is printed -4.114116E-14 and
  taken as +4.114116E-14. As printed the corners of the picture are blurred by 100 mm; with the plus
  sign all spots are 0.1 to 0.4 mm (rms), and the picture has the printed magnification of 109.6 at
  all points.
- All lenses and mirrors have one common axis. The display lies beside it: its middle is 5.4 above
  the axis, and the middle of the screen 589.827 above it.
- The display is 8.309 high (y) and 11.0786 wide (x).
- The stop of the patent is virtual, a circle with a radius of 6.52828 at surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
