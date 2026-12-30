# Projection lens for display panels, 436 nm, 1.25 times larger, NA 0.1

- lens: US6867922B1/example-17
- source: US6867922B1
- example: Numerical Example 17, FIG. 49, in text.md
- type: lithography, lenses
- elements: 26
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.25
- numerical_aperture: 0.1
- wavelength_um: 0.4358
- reading: AI

## Description

A lens by Canon that makes the picture 1.25 times larger, for liquid crystal displays. It works with
the g line of a mercury lamp. Strong negative groups keep the image flat, and 5 aspheric surfaces
correct the rest, so 26 lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 435.8 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 90.538 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- Numerical aperture at the object 0.125.
- Field: image heights up to 42.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2173.919 | 17 | 1.603377 |  |
| 2 | 415.839 | 49.2 | air | asphere |
| 3 | -10081.321 | 26.766 | 1.594224 |  |
| 4 | -328.287 | 10.248 | air |  |
| 5 | 1129.412 | 28.656 | 1.594224 |  |
| 6 | -308.478 | 2.981 | air |  |
| 7 | 347.593 | 20.835 | 1.594224 |  |
| 8 | 30560.909 | 9.47 | air |  |
| 9 | 192.586 | 28.028 | 1.594224 |  |
| 10 | 600.221 | 21.523 | 1.603377 |  |
| 11 | 113.162 | 42.174 | air |  |
| 12 | -1287.217 | 17.646 | 1.603377 |  |
| 13 | 201.828 | 24.439 | air | asphere |
| 14 | -230.109 | 18.46 | 1.594224 |  |
| 15 | 129.305 | 38.186 | 1.603377 |  |
| 16 | -310.734 | 7.182 | air |  |
| 17 | 302.807 | 25.115 | 1.480884 |  |
| 18 | -190.854 | 4.421 | air |  |
| 19 | 340.589 | 19.913 | 1.480884 |  |
| 20 | -219.421 | 3.874 | air |  |
| 21 | -181.985 | 15 | 1.603377 |  |
| 22 | 160.986 | 81.067 | air |  |
| 23 | -141.832 | 15.077 | 1.603377 |  |
| 24 | -271.52 | 12.534 | air |  |
| 25 | 892.494 | 23.757 | 1.480884 |  |
| 26 | -165.761 | 16.728 | air |  |
| 27 | 641.696 | 18.838 | 1.480884 | asphere |
| 28 | -315.023 | 0.152 | air |  |
| 29 | 287.866 | 21.464 | 1.480884 |  |
| 30 | 4039.331 | 3.404 | air |  |
| 31 | 191.617 | 37.59 | 1.603377 |  |
| 32 | -258.209 | 22.761 | 1.594224 |  |
| 33 | 130.065 | 41.379 | air |  |
| 34 | -429.13 | 12.144 | 1.603377 | asphere |
| 35 | 941.156 | 61.542 | air |  |
| 36 | -105.3 | 24.184 | 1.603377 |  |
| 37 | -3332.376 | 27.927 | 1.594224 |  |
| 38 | -183.797 | 14.302 | air |  |
| 39 | -113.095 | 33.829 | 1.603377 |  |
| 40 | -6034 | 0.1 | air |  |
| 41 | 4882.455 | 41.773 | 1.594224 |  |
| 42 | -231.974 | 0.1 | air |  |
| 43 | 784.515 | 28.037 | 1.594224 |  |
| 44 | -400.816 | 0.1 | air |  |
| 45 | 259.744 | 24.506 | 1.594224 |  |
| 46 | 1013.135 | 48.052 | air |  |
| 47 | -991.262 | 20 | 1.603377 | asphere |
| 48 | -5753.507 | 96.998 | air |  |

The number in the material column is the index at 435.8 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.732651E-10 | 8.978816E-14 | 6.67687E-19 | 2.1087E-23 |
| 13 | 0 | 3.987781E-08 | 6.882497E-13 | -3.270833E-17 | -1.827952E-20 |
| 27 | 0 | -1.383683E-08 | -4.200987E-13 | -4.907919E-18 | -1.233173E-23 |
| 34 | 0 | 6.89223E-08 | 5.467352E-12 | 1.616376E-16 | 2.002978E-20 |
| 47 | 0 | -7.437008E-09 | 7.059486E-14 | 1.729433E-18 | -6.31566E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1.25 |  | 0.005 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 96.998 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 22 the middle rays reach the image nearly straight, so that is the best guess.
- The text also gives the indices at 404.7 nm: 1.607780, 1.600939 and 1.483290.
- The last thickness is not printed. It is the printed length of 1250 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 85 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
