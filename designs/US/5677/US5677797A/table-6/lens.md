# Magnifier with relay for a head-worn display, 12.6997 mm

- lens: US5677797A/table-6
- source: US5677797A
- example: Table 6, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: infinity
- focal_length_mm: -12.6997
- f_number: 1.9
- half_field_deg: 35.0
- wavelength_um: 0.54607
- reading: AI

## Description

A magnifier for a small display that is worn on the head or built into a helmet, by U.S. Precision
Lens, from the patent "Method for correcting field curvature". The light is traced from the eye to
the display. The eyepiece makes a picture inside the tube, and a second group with many aspheres
makes it smaller on the display. A lens near the middle has the task to make the picture flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.2 | air | stop, the pupil of the eye |
| 2 | -58.636 | 10 | ACRYLIC |  |
| 3 | -20.9887 | 24 | air | asphere |
| 4 | infinity | 32 | air | flat mirror, light drawn straight |
| 5 | 675.5401 | 11 | ACRYLIC |  |
| 6 | -82.5756 | 0.192 | air | asphere |
| 7 | 675.5401 | 11 | ACRYLIC |  |
| 8 | -82.5756 | 103.5256 | air | asphere |
| 9 | infinity | 20 | air | flat mirror, light drawn straight |
| 10 | 44.6622 | 8 | ACRYLIC | asphere |
| 11 | -31.0249 | 0.95 | air |  |
| 12 | -24.3594 | 2 | STYRENE |  |
| 13 | -54.8983 | 0.2 | air |  |
| 14 | 44.6622 | 8 | ACRYLIC | asphere |
| 15 | -31.0249 | 0.95 | air |  |
| 16 | -24.3594 | 2 | STYRENE |  |
| 17 | -54.8983 | 20.08791 | air |  |
| 18 | 16 | 7 | ACRYLIC |  |
| 19 | -31.188 | 8.07489 | air | asphere |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5154E-06 | -3.21E-07 | 4.009E-10 | 5.416E-12 | -2.4404E-14 | 3.2668E-17 |
| 6 | 3 | -1.2464E-06 | 1.5319E-09 | 4.6979E-13 | -1.064E-15 | 4.5548E-19 | 1.8313E-23 |
| 8 | 3 | -1.2464E-06 | 1.5319E-09 | 4.6979E-13 | -1.064E-15 | 4.5548E-19 | 1.8313E-23 |
| 10 | 0 | 2.0238E-06 | 2.2361E-08 | -1.0468E-10 | 4.7241E-13 | 2.0573E-17 | 1.333E-19 |
| 14 | 0 | 2.0238E-06 | 2.2361E-08 | -1.0468E-10 | 4.7241E-13 | 2.0573E-17 | 1.333E-19 |
| 19 | 4.9135 | 6.2842E-04 | -2.2704E-06 | -1.3346E-08 | 7.3415E-11 | 1.2138E-12 | -7.1008E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -12.6997 | mm | 0.0253994 | printed | Table 6 |
| bf | paraxial image from the last surface of the table |  | 8.07489 | mm | 0.13 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The patent has two flat mirrors at surfaces 4 and 9 and prints all distances behind them as
  positive, as if the light went straight on. They are kept as planes in air here.
- The focal length is negative because there is a picture inside the lens.
- The plane surface 1 is the pupil where the eye is. The table starts there.
- Conic constant: the patent prints it as CONST. It is used as the usual K.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
