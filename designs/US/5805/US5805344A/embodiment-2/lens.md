# Lithography lens for 248 nm, NA 0.56

- lens: US5805344A/embodiment-2
- source: US5805344A
- example: Second embodiment, in text.md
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

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 112.42 from surface 1.
- Stop: not given in the text. Use surface 30. No expected value depends on it.
- Numerical aperture at the object 0.14.
- Field: image heights up to 11.85.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -918.01 | 29.281 | 1.5084 |  |
| 2 | -226.723 | 1.015 | air |  |
| 3 | 197.5077 | 35.504 | 1.5084 |  |
| 4 | -436.3992 | 0.9 | air |  |
| 5 | 401.4765 | 25.145 | 1.5084 |  |
| 6 | 169.5548 | 14.473 | air |  |
| 7 | -466.0571 | 7.085 | 1.5084 |  |
| 8 | 220.0642 | 25.179 | air |  |
| 9 | -2519.6149 | 11.761 | 1.5084 |  |
| 10 | 225.1572 | 46.41 | air |  |
| 11 | -83.4467 | 11.744 | 1.5084 |  |
| 12 | 575.7315 | 10.248 | air |  |
| 13 | 4614.1788 | 34.259 | 1.5084 |  |
| 14 | -159.8067 | 0.906 | air |  |
| 15 | 630.2516 | 42.049 | 1.5084 |  |
| 16 | -224.442 | 0.9 | air |  |
| 17 | 525.5979 | 27.738 | 1.5084 |  |
| 18 | -577.7859 | 0.9 | air |  |
| 19 | 421.4433 | 22.686 | 1.5084 |  |
| 20 | -1393.5376 | 0.9 | air |  |
| 21 | 207.4893 | 29.821 | 1.5084 |  |
| 22 | 827.0193 | 58.785 | air |  |
| 23 | -787.7625 | 8.546 | 1.5084 |  |
| 24 | 104.7597 | 24.059 | air |  |
| 25 | -195.7892 | 11.245 | 1.5084 |  |
| 26 | 291.7525 | 60.021 | air |  |
| 27 | -75.8912 | 11.56 | 1.5084 |  |
| 28 | 2363.2066 | 11.58 | air |  |
| 29 | -287.0462 | 22.5 | 1.5084 |  |
| 30 | -145.9749 | 1.348 | air |  |
| 31 | -5220.9017 | 40.372 | 1.5084 |  |
| 32 | -149.1133 | 0.9 | air |  |
| 33 | 669.4812 | 34.56 | 1.5084 |  |
| 34 | -352.4399 | 0.9 | air |  |
| 35 | 259.9778 | 32.204 | 1.5084 |  |
| 36 | 2252.3734 | 0.9 | air |  |
| 37 | 168.0113 | 28.182 | 1.5084 |  |
| 38 | 357.0361 | 0.901 | air |  |
| 39 | 111.0821 | 74.558 | 1.5084 |  |
| 40 | 77.6094 | 54.365 | air |  |
| 41 | 48.1923 | 18 | 1.5084 |  |
| 42 | 104.8219 | 13.194 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.56 |  | 0.0056 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13.194 | mm | 0.053 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 30 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the numerical aperture 0.56 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 23.7 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
