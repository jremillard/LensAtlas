# Projection lens for a television tube, 73.2 mm, F/1

- lens: US5357373A/example-1
- source: US5357373A
- example: Experiment example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 73.2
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
| 1 | 65.0935 | 7.643 | 1.49193 / 58.04 | asphere |
| 2 | 180.4744 | 10.102 | air | asphere |
| 3 | -53.8844 | 3.5 | 1.49193 / 58.04 | asphere |
| 4 | -74.8391 | 4.866 | air | asphere |
| 5 | 72.816 | 21.5 | 1.51680 / 64.20 |  |
| 6 | -120.5622 | 15.62 | air |  |
| 7 | -403.5096 | 7.8 | 1.49133 / 58.45 | asphere |
| 8 | -87.0411 | 29.001 | air | asphere |
| 9 | -41.9562 | 3.2 | 1.49080 / 58.18 | asphere |
| 10 | -45 | 8 | 1.43828 / 63.80 | cooling liquid |
| 11 | infinity | 14.1 | 1.55206 / 57.00 | glass of the tube |
| 12 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.39128E-06 | -7.04233E-10 | -2.34039E-13 | 1.54546E-16 |
| 2 | 0 | -9.75282E-07 | -7.28753E-10 | 1.3477E-12 | -4.32777E-16 |
| 3 | 0 | 9.76069E-06 | -4.95042E-09 | 2.22734E-12 | -5.94013E-16 |
| 4 | 0 | 1.00671E-05 | -5.51495E-09 | 1.30134E-12 | -1.38681E-16 |
| 7 | 0 | -1.19785E-06 | 9.3358E-10 | -1.864E-12 | 9.10699E-16 |
| 8 | 0 | -2.92322E-07 | 8.13352E-10 | -1.54755E-12 | 8.40542E-16 |
| 9 | 0 | -2.15669E-06 | 2.82314E-10 | 6.99156E-13 | -4.02743E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.2 | mm | 0.37 | printed | text |
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 0.12 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints the term with r^10 as -0.0594013 x 10^-15. With it the light on the
  axis does not meet (more than 1000 wavelengths). With -0.594013 x 10^-15 it does (about 50 at NA
  0.45), so there is one zero too many.
- Object distance: the patent prints d_0 = -598.748 mm for its aberration tables and says that it is
  the distance to the screen plus 50 mm. So the screen is 648.748 mm in front of surface 1. The
  image then lies near the printed place.
- The tube face at the end of the table is curved with a radius of -350 mm.
- Half field: the text says 34 degrees or more.
- F-number: printed as aperture ratio 1.0.
- The table was read by an AI from the text of the patent and traced before it was taken.
