# Magnifier with relay for a head-worn display, 14.9999 mm

- lens: US5677797A/table-3
- source: US5677797A
- example: Table 3, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: infinity
- focal_length_mm: -14.9999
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
| 2 | -32.302 | 8 | ACRYLIC |  |
| 3 | -18.3471 | 54.19995 | air | asphere |
| 4 | 118.5313 | 19.47312 | ACRYLIC |  |
| 5 | -49.4826 | 100.1716 | air | asphere |
| 6 | 15.9114 | 11 | ACRYLIC |  |
| 7 | -15.4065 | 2.38381 | air | asphere |
| 8 | -13.9051 | 2 | STYRENE | asphere |
| 9 | -323.8162 | 13.40627 | air |  |
| 10 | 26.7236 | 5 | ACRYLIC | asphere |
| 11 | -11.2537 | 9.45891 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.6562E-05 | -3.6438E-07 | -3.6062E-10 | 6.6081E-12 | 1.7679E-14 | -1.2069E-16 |
| 5 | 0 | -2.9376E-06 | 2.4968E-10 | 2.427E-12 | 1.781E-15 | -3.8721E-18 | 1.4407E-21 |
| 7 | -3 | 8.534E-05 | -9.5896E-07 | 1.2808E-08 | -1.5451E-10 | -2.6787E-12 | 5.019E-14 |
| 8 | 0 | 1.3609E-04 | -1.1981E-07 | -3.2628E-08 | 4.607E-11 | 7.3363E-12 | -6.2999E-14 |
| 10 | 4.9135 | -6.588E-04 | 1.6493E-06 | 1.5797E-08 | -1.0563E-10 | -2.953E-12 | 1.8482E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -14.9999 | mm | 0.0299998 | printed | Table 3 |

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
