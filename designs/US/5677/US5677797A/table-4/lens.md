# Magnifier with relay for a head-worn display, 15.0006 mm

- lens: US5677797A/table-4
- source: US5677797A
- example: Table 4, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: infinity
- focal_length_mm: -15.0006
- f_number: 3.0
- half_field_deg: 30.5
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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | stop, the pupil of the eye |
| 2 | -71.5278 | 8 | ACRYLIC |  |
| 3 | -21.1064 | 56.57085 | air | asphere |
| 4 | 138.2575 | 15 | ACRYLIC |  |
| 5 | -45.8961 | 99.64487 | air | asphere |
| 6 | 16.4768 | 11 | ACRYLIC |  |
| 7 | -12.1404 | 0.2 | air | asphere |
| 8 | -15.168 | 2 | STYRENE | asphere |
| 9 | 789.5538 | 18.28585 | air | asphere |
| 10 | 33.4153 | 6 | STYRENE | asphere |
| 11 | -19.4447 | 8.28784 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0807E-05 | -2.3962E-07 | -9.2108E-10 | 6.76E-12 | 1.9246E-14 | -1.074E-16 |
| 5 | 0 | -4.6999E-06 | 5.0834E-09 | 2.259E-12 | -1.9168E-15 | -6.2665E-18 | 5.0428E-21 |
| 7 | -3 | -3.5892E-05 | -8.0915E-07 | 1.8016E-08 | 7.6667E-11 | -1.463E-12 | -4.9539E-15 |
| 8 | 0 | 2.951E-05 | -5.9812E-07 | 5.4454E-09 | 1.1894E-10 | 1.5439E-12 | -3.0445E-14 |
| 9 | 0 | -2.6302E-06 | -6.6902E-08 | 1.7895E-09 | -7.8375E-12 | -3.3252E-14 | 6.0713E-15 |
| 10 | 4.9135 | -5.1905E-04 | 2.4229E-06 | 2.053E-08 | -9.5891E-11 | -3.8615E-12 | 2.8041E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -15.0006 | mm | 0.0300012 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The focal length is negative because there is a picture inside the lens.
- The plane surface 1 is the pupil where the eye is. The table starts there.
- Conic constant: the patent prints it as CONST. It is used as the usual K.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
