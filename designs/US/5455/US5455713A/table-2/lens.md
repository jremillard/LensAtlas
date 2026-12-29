# Projection lens for a television tube, 127.2 mm, F/1.2

- lens: US5455713A/table-2
- source: US5455713A
- example: Table 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 127.243
- f_number: 1.22
- half_field_deg: 33.8
- magnification: -0.0263
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "High performance,
thermally-stabilized projection television lens systems". It throws the picture of a bright
one-color tube on a large screen. A weak front lens with aspheres corrects the errors of the wide
beam, the lenses in the middle do the work, and a strong negative lens stands at the tube. Most of
the power is in glass, so warmth hardly moves the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4991.994 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | air |  |
| 2 | 364.1018 | 10 | 1.49354 / 57.3 | asphere |
| 3 | 315.0393 | 13.30089 | air | asphere |
| 4 | -564.5333 | 10 | 1.49354 / 57.3 | asphere |
| 5 | 443.1041 | 3.80988 | air | asphere |
| 6 | 158.8305 | 23.33 | 1.66152 / 50.6 |  |
| 7 | -236.7689 | 8.47164 | air |  |
| 8 | -690.1444 | 6.79 | 1.76859 / 26.3 |  |
| 9 | 118.3896 | 0.06 | air |  |
| 10 | 118.8521 | 20.86 | 1.64129 / 55.2 |  |
| 11 | -570.6875 | 0.18 | air |  |
| 12 | 102.2173 | 26.11 | 1.51872 / 64.0 |  |
| 13 | -229.9412 | 5.15133 | air |  |
| 14 | -169.8054 | 10.19 | 1.49354 / 57.3 | asphere |
| 15 | -401.101 | 61.6438 | air | asphere |
| 16 | -61.0496 | 5 | 1.49354 / 57.3 | asphere |
| 17 | -62 | 9.1 | 1.44300 / 50.0 | cooling liquid |
| 18 | infinity | 11 | 1.51900 / 60.0 | glass of the tube |
| 19 | infinity | 0.00264 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.475E-09 | -3.9982E-11 | -5.0783E-15 | -3.6731E-18 | -1.3571E-21 | 5.4012E-25 |
| 3 | 0 | 5.5274E-07 | 4.1754E-11 | 2.9134E-15 | 1.2366E-18 | -5.2096E-22 | -2.6371E-25 |
| 4 | 0 | -6.0803E-08 | 1.4771E-10 | -1.0279E-14 | 8.1167E-18 | 1.165E-21 | -9.6519E-25 |
| 5 | 0 | -3.9656E-07 | 1.0623E-10 | -1.8164E-14 | 4.4396E-18 | -6.4033E-23 | -2.1545E-25 |
| 14 | 0 | 1.278E-06 | -2.7344E-10 | 4.3782E-14 | -1.7826E-17 | 4.9563E-21 | -6.8289E-25 |
| 15 | 0 | 1.4919E-06 | -1.3229E-10 | -7.4159E-14 | 3.7147E-17 | -8.7666E-21 | 1.4181E-25 |
| 16 | 0 | -1.6754E-06 | 1.3128E-09 | -4.1149E-13 | -1.7809E-16 | 1.4156E-19 | -2.6114E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 127.243 | mm | 0.254486 | printed | Table 2 |
| magnification | magnification |  | -0.0263 |  | 0.000105 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
