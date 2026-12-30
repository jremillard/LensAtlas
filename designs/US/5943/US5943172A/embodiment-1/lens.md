# Lithography lens for 248 nm, NA 0.56

- lens: US5943172A/embodiment-1
- source: US5943172A
- example: First embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.56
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

- Object at a distance of 112.464 from surface 1.
- Stop: not given in the text. Use surface 30. No expected value depends on it.
- Numerical aperture at the object 0.14.
- Field: image heights up to 12.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -916.3447 | 27.162 | 1.5084 |  |
| 2 | -227.7329 | 0.905 | air |  |
| 3 | 199.0597 | 36.216 | 1.5084 |  |
| 4 | -441.339 | 0.905 | air |  |
| 5 | 403.0175 | 20.824 | 1.5084 |  |
| 6 | 167.8288 | 16.065 | air |  |
| 7 | -483.1057 | 7.13 | 1.5084 |  |
| 8 | 221.4332 | 28.363 | air |  |
| 9 | -2401.9576 | 11.837 | 1.5084 |  |
| 10 | 233.007 | 46.017 | air |  |
| 11 | -84.3358 | 11.82 | 1.5084 |  |
| 12 | 579.7483 | 10.191 | air |  |
| 13 | 4476.822 | 34.877 | 1.5084 |  |
| 14 | -161.1413 | 0.912 | air |  |
| 15 | 630.733 | 40.743 | 1.5084 |  |
| 16 | -225.6397 | 0.905 | air |  |
| 17 | 525.5971 | 27.516 | 1.5084 |  |
| 18 | -583.4444 | 0.905 | air |  |
| 19 | 424.569 | 22.635 | 1.5084 |  |
| 20 | -1400.3503 | 0.905 | air |  |
| 21 | 209.4409 | 33.252 | 1.5084 |  |
| 22 | 817.5253 | 57.033 | air |  |
| 23 | -782.956 | 8.601 | 1.5084 |  |
| 24 | 105.2749 | 23.807 | air |  |
| 25 | -197.0602 | 11.318 | 1.5084 |  |
| 26 | 296.259 | 60.248 | air |  |
| 27 | -76.2987 | 11.634 | 1.5084 |  |
| 28 | 2351.2231 | 11.723 | air |  |
| 29 | -288.0927 | 22.635 | 1.5084 |  |
| 30 | -146.8438 | 1.357 | air |  |
| 31 | -5331.1673 | 40.743 | 1.5084 |  |
| 32 | -150.1084 | 0.905 | air |  |
| 33 | 673.7285 | 32.595 | 1.5084 |  |
| 34 | -354.6255 | 0.905 | air |  |
| 35 | 261.6974 | 32.429 | 1.5084 |  |
| 36 | 2282.597 | 0.905 | air |  |
| 37 | 169.2184 | 28.674 | 1.5084 |  |
| 38 | 359.4642 | 0.907 | air |  |
| 39 | 111.9123 | 75.365 | 1.5084 |  |
| 40 | 77.9246 | 54.152 | air |  |
| 41 | 48.6404 | 18.461 | 1.5084 |  |
| 42 | 105.9265 | 13.0519 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.56 |  | 0.0056 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 30 the middle rays reach the image nearly straight, so that is the best guess.
- Correction: the row of surface 26 has the number 28 in the text. The radius of surface 29 is
  printed as 288.0927 and works only as -288.0927.
- Correction: the thickness of the surfaces 4 and 18 is printed as 9.905. With 0.905, as between the
  other lenses, the magnification is 0.2500, the whole length is the 1000 mm that follow from the
  printed ratios, and the path difference is a few hundredths of a wavelength.
- Aperture: the numerical aperture 0.56 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 24.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.07 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
