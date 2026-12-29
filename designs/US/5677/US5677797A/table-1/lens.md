# Magnifier with relay for a head-worn display, 14.9943 mm

- lens: US5677797A/table-1
- source: US5677797A
- example: Table 1, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: infinity
- focal_length_mm: -14.9943
- f_number: 3.0
- half_field_deg: 30.0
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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | stop, the pupil of the eye |
| 2 | -22.9729 | 8 | ACRYLIC |  |
| 3 | -15.6086 | 53.09448 | air | asphere |
| 4 | 120.5446 | 15 | ACRYLIC |  |
| 5 | -42.4406 | 106.6894 | air | asphere |
| 6 | 15.2105 | 11 | ACRYLIC |  |
| 7 | -18.5372 | 1.38349 | air | asphere |
| 8 | -18.1925 | 2 | STYRENE | asphere |
| 9 | -80.3247 | 15.63746 | air |  |
| 10 | 66.3315 | 5 | ACRYLIC | asphere |
| 11 | -11.3889 | 7.35031 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.356E-05 | -2.4581E-07 | 1.6628E-11 | 2.4275E-12 | 6.5109E-15 | -3.4614E-17 |
| 5 | 0 | -1.0887E-06 | 1.4577E-10 | 2.6397E-12 | 2.2942E-15 | -3.7671E-18 | 6.4132E-22 |
| 7 | -3 | 8.9328E-06 | -1.1283E-07 | 9.5436E-10 | 1.5455E-12 | -7.9841E-14 | -1.9438E-15 |
| 8 | 0 | 2.329E-06 | -9.3499E-07 | 6.8544E-09 | 8.7586E-11 | -1.9058E-13 | -1.3501E-14 |
| 10 | 4.9135 | -8.6303E-04 | 2.0708E-06 | 2.9765E-08 | -5.0935E-11 | -4.2623E-12 | -9.3135E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -14.9943 | mm | 0.0299886 | printed | Table 1 |
| bf | paraxial image from the last surface of the table |  | 7.35031 | mm | 0.17 | printed | Table 1 |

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
