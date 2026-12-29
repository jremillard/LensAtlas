# Projection lens for a television tube, 73.6 mm, F/1

- lens: US5357373A/example-3
- source: US5357373A
- example: Experiment example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 73.6
- f_number: 1.0
- half_field_deg: 34
- wavelength_um: 0.546
- reading: AI

## Description

A lens for projection television, by Pioneer, from the patent "Image projection lens". It throws the
picture of a bright one-color tube on a large screen. It has five groups with one lens each. Four
lenses are of plastic, only the strongest one is of glass. The distances are chosen so that warmth
does not blur the picture. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm), as the patent says.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 648.748 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.2652 | 6.7 | 1.49193 / 58.04 | asphere |
| 2 | 200 | 12.918 | air | asphere |
| 3 | -79.3914 | 3.5 | 1.49193 / 58.04 | asphere |
| 4 | -122.7043 | 3.278 | air | asphere |
| 5 | 81.3717 | 21.6 | 1.58913 / 61.25 |  |
| 6 | -113.2159 | 14.035 | air |  |
| 7 | -150.1902 | 6.902 | 1.49133 / 58.45 | asphere |
| 8 | -69.2083 | 34.577 | air | asphere |
| 9 | -47.7897 | 3.2 | 1.49080 / 58.18 |  |
| 10 | -44 | 8 | 1.43828 / 63.80 | cooling liquid, asphere |
| 11 | infinity | 14.1 | 1.55206 / 57.00 | glass of the tube |
| 12 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.57018E-06 | -2.69343E-10 | -1.12621E-13 | 1.11875E-16 |
| 2 | 0 | -6.00364E-07 | 7.72052E-11 | 8.31872E-14 | -4.85944E-17 |
| 3 | 0 | 5.30187E-06 | -3.36652E-09 | 2.5442E-13 | 1.62868E-16 |
| 4 | 0 | 5.53483E-06 | -4.23425E-09 | 8.73632E-13 | 1.64097E-16 |
| 7 | 0 | -1.63531E-06 | 1.00133E-09 | -1.89549E-12 | 1.40836E-15 |
| 8 | 0 | -1.03979E-06 | 2.16877E-09 | -2.95327E-12 | 1.802828E-15 |
| 10 | 0 | -2.73433E-06 | -6.9669E-10 | 1.69059E-12 | -9.69289E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.6 | mm | 0.43 | printed | text |
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 0.8 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the patent prints d_0 = -598.748 mm for its aberration tables and says that it is
  the distance to the screen plus 50 mm. So the screen is 648.748 mm in front of surface 1. The
  image then lies near the printed place.
- The tube face at the end of the table is curved with a radius of -350 mm.
- Half field: the text says 34 degrees or more.
- F-number: printed as aperture ratio 1.0.
- The table was read by an AI from the text of the patent and traced before it was taken.
