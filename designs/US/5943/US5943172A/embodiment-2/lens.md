# Lithography lens for 248 nm, NA 0.57

- lens: US5943172A/embodiment-2
- source: US5943172A
- example: Second embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.57
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Groups of lenses with positive
and negative power take turns to make the image flat. All lenses are of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 104.463 from surface 1.
- Stop: not given in the text. Use surface 30. No expected value depends on it.
- Numerical aperture at the object 0.1425.
- Field: image heights up to 13.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1005.7303 | 27.057 | 1.5084 |  |
| 2 | -242.3713 | 0.902 | air |  |
| 3 | 198.7984 | 36.076 | 1.5084 |  |
| 4 | -410.6835 | 0.902 | air |  |
| 5 | 410.6569 | 20.743 | 1.5084 |  |
| 6 | 164.0982 | 16.968 | air |  |
| 7 | -577.3546 | 7.103 | 1.5084 |  |
| 8 | 220.5003 | 21.722 | air |  |
| 9 | -2299.6759 | 11.791 | 1.5084 |  |
| 10 | 239.8323 | 56.834 | air |  |
| 11 | -83.866 | 11.774 | 1.5084 |  |
| 12 | 569.383 | 9.926 | air |  |
| 13 | 4369.6878 | 36.076 | 1.5084 |  |
| 14 | -161.8797 | 0.908 | air |  |
| 15 | 618.2334 | 46.898 | 1.5084 |  |
| 16 | -226.6034 | 0.902 | air |  |
| 17 | 517.8291 | 28.86 | 1.5084 |  |
| 18 | -596.5503 | 0.902 | air |  |
| 19 | 420.173 | 22.547 | 1.5084 |  |
| 20 | -1486.4541 | 0.902 | air |  |
| 21 | 207.6906 | 33.123 | 1.5084 |  |
| 22 | 763.7778 | 58.329 | air |  |
| 23 | -749.2745 | 4.711 | 1.5084 |  |
| 24 | 105.2462 | 25.616 | air |  |
| 25 | -192.2109 | 8.636 | 1.5084 |  |
| 26 | 289.9961 | 61.304 | air |  |
| 27 | -76.3017 | 11.413 | 1.5084 |  |
| 28 | 2375.1095 | 11.543 | air |  |
| 29 | -293.8675 | 23.754 | 1.5084 |  |
| 30 | -146.9279 | 1.351 | air |  |
| 31 | -5982.1919 | 38.778 | 1.5084 |  |
| 32 | -150.0799 | 0.902 | air |  |
| 33 | 668.2708 | 32.468 | 1.5084 |  |
| 34 | -358.0266 | 0.902 | air |  |
| 35 | 260.1426 | 32.303 | 1.5084 |  |
| 36 | 2254.1516 | 0.902 | air |  |
| 37 | 168.415 | 28.563 | 1.5084 |  |
| 38 | 356.6433 | 0.904 | air |  |
| 39 | 111.6498 | 74.854 | 1.5084 |  |
| 40 | 76.7274 | 53.929 | air |  |
| 41 | 48.9164 | 18.814 | 1.5084 |  |
| 42 | 110.4062 | 12.6462 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.57 |  | 0.0057 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 30 the middle rays reach the image nearly straight, so that is the best guess.
- Correction: the thickness of surface 27 is printed as 1.413 and the one of surface 3 as 35.076.
  With 11.413 and 36.076 the magnification is 0.2500, the whole length is the 1000 mm that follow
  from the printed ratios, and the path difference is a few hundredths of a wavelength.
- Aperture: the numerical aperture 0.57 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 26 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
