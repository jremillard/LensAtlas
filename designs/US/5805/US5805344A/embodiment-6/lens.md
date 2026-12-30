# Lithography lens for 248 nm, NA 0.6

- lens: US5805344A/embodiment-6
- source: US5805344A
- example: Sixth embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica. The last lens has an aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 80.374 from surface 1.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 11.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1043.71 | 88.597 | 1.5084 |  |
| 2 | -251.9259 | 0.869 | air |  |
| 3 | 214.6715 | 45.354 | 1.5084 |  |
| 4 | -527.5931 | 0.805 | air |  |
| 5 | 339.041 | 7.148 | 1.5084 |  |
| 6 | 119.9769 | 20.589 | air |  |
| 7 | -513.5016 | 6.469 | 1.5084 |  |
| 8 | 370.4852 | 14.053 | air |  |
| 9 | -493.2523 | 10.739 | 1.5084 |  |
| 10 | 311.7938 | 36.894 | air |  |
| 11 | -78.7992 | 10.724 | 1.5084 |  |
| 12 | 535.3653 | 8.195 | air |  |
| 13 | 6096.246 | 39.479 | 1.5084 |  |
| 14 | -151.846 | 0.827 | air |  |
| 15 | 541.8596 | 48.739 | 1.5084 |  |
| 16 | -231.6198 | 0.821 | air |  |
| 17 | 468.0735 | 38.476 | 1.5084 |  |
| 18 | -550.7152 | 0.821 | air |  |
| 19 | 391.2085 | 25.66 | 1.5084 |  |
| 20 | -1843.0508 | 0.821 | air |  |
| 21 | 201.4257 | 24.826 | 1.5084 |  |
| 22 | 763.0175 | 63.432 | air |  |
| 23 | -850.667 | 7.804 | 1.5084 |  |
| 24 | 94.7518 | 27.586 | air |  |
| 25 | -145.5262 | 10.268 | 1.5084 |  |
| 26 | 410.8385 | 48.747 | air |  |
| 27 | -69.9031 | 10.555 | 1.5084 |  |
| 28 | 2477.589 | 10.405 | air |  |
| 29 | -311.1732 | 22.756 | 1.5084 |  |
| 30 | -131.8814 | 1.231 | air |  |
| 31 | -6862.7408 | 32.505 | 1.5084 |  |
| 32 | -142.2005 | 0.821 | air |  |
| 33 | 594.5368 | 44.464 | 1.5084 |  |
| 34 | -336.946 | 0.821 | air |  |
| 35 | 233.2823 | 30.775 | 1.5084 |  |
| 36 | 1678.8294 | 0.821 | air |  |
| 37 | 150.491 | 33.272 | 1.5084 |  |
| 38 | 322.4344 | 0.823 | air |  |
| 39 | 100.4797 | 61.637 | 1.5084 |  |
| 40 | 70.0396 | 50.454 | air |  |
| 41 | 44.7238 | 18.586 | 1.5084 |  |
| 42 | 93.5811 | 10.952 | air | asphere |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 42 | -1.24035 | 2.796584E-07 | -2.375848E-10 | 1.012624E-12 | -9.704745E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.952 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 31 the middle rays reach the image nearly straight, so that is the best guess.
- The conic constant k of the patent is 1 + K here: it prints -0.24035, and K is -1.24035. Read as K
  itself, the blur at the edge of the field would be 13 micrometers instead of 0.5.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 23.3 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
