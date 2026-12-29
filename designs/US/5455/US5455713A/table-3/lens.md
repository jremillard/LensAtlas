# Projection lens for a television tube, 119.1 mm, F/1.1

- lens: US5455713A/table-3
- source: US5455713A
- example: Table 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 119.103
- f_number: 1.15
- half_field_deg: 32.4
- magnification: -0.098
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

- Object at a distance of 1379.227 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -105.5751 | 8.37 | 1.49354 / 57.3 | asphere |
| 2 | -672.309 | 0.5 | air | asphere |
| 3 | 146.2882 | 31.28 | 1.66152 / 50.6 |  |
| 4 | -146.2882 | 10.94176 | air |  |
| 5 | -177.6879 | 6.27 | 1.76168 / 27.3 |  |
| 6 | 159.6634 | 0.077 | air |  |
| 7 | 160.7283 | 20.82 | 1.64129 / 55.2 |  |
| 8 | -275.5658 | 0.2 | air |  |
| 9 | 104.2756 | 31.11 | 1.51872 / 64.0 |  |
| 10 | -203.4184 | 7.927 | air |  |
| 11 | -130.6706 | 9.41 | 1.49354 / 57.3 | asphere |
| 12 | -171.7183 | 75.09294 | air | asphere |
| 13 | -60.3931 | 5 | 1.49354 / 57.3 | asphere |
| 14 | -64 | 6 | 1.43900 / 50.0 | cooling liquid |
| 15 | infinity | 11 | 1.53700 / 50.0 | glass of the tube |
| 16 | infinity | -0.00323 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.3652E-07 | -4.4531E-11 | 5.4941E-15 | 3.7264E-19 | -3.7508E-22 | 5.7601E-26 |
| 2 | 0 | 5.5034E-07 | -5.8945E-12 | -6.4833E-15 | 5.7314E-18 | -1.5632E-21 | 1.626E-25 |
| 11 | 0 | 1.2099E-06 | -9.9835E-11 | -2.2009E-14 | 1.7607E-19 | 8.0463E-22 | -1.5432E-25 |
| 12 | 0 | 1.408E-06 | -2.7101E-11 | -4.6786E-14 | 9.4502E-18 | -1.8109E-21 | -1.0423E-26 |
| 13 | 0 | -1.1307E-06 | 6.5998E-10 | -1.7435E-13 | -1.8313E-17 | 2.0247E-20 | -3.1834E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 119.103 | mm | 0.238206 | printed | Table 3 |
| magnification | magnification |  | -0.098 |  | 0.000392 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
