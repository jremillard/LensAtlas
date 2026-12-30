# Lithography lens for 248 nm, NA 0.6

- lens: US5831770A/embodiment-3
- source: US5831770A
- example: Third embodiment, Table 5, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Light from reticle and to the
wafer runs parallel to the axis (telecentric on both sides). Six groups of lenses, all of fused
silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 95.003 from surface 1.
- Stop: 9.397 behind surface 36, the middle of the space.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 844.6716 | 10 | 1.50839 |  |
| 2 | 337.4058 | 6.889 | air |  |
| 3 | 759.113 | 22.831 | 1.50839 |  |
| 4 | -262.0553 | 1 | air |  |
| 5 | 217.6427 | 26.603 | 1.50839 |  |
| 6 | -534.9914 | 1 | air |  |
| 7 | 183.8843 | 29.857 | 1.50839 |  |
| 8 | 111.4376 | 10.28 | air |  |
| 9 | 193.5337 | 16.931 | 1.50839 |  |
| 10 | 115.6829 | 16.544 | air |  |
| 11 | 245.169 | 10 | 1.50839 |  |
| 12 | 127.6105 | 21.019 | air |  |
| 13 | -190.1592 | 10 | 1.50839 |  |
| 14 | 283.0702 | 24.86 | air |  |
| 15 | -104.8898 | 10 | 1.50839 |  |
| 16 | -1001.146 | 13.747 | air |  |
| 17 | -222.1635 | 20.324 | 1.50839 |  |
| 18 | -143.89 | 1 | air |  |
| 19 | 7821.822 | 29.083 | 1.50839 |  |
| 20 | -237.2346 | 1 | air |  |
| 21 | 824.8234 | 36.685 | 1.50839 |  |
| 22 | -255.2286 | 1 | air |  |
| 23 | 293.9218 | 37.474 | 1.50839 |  |
| 24 | -509.726 | 1 | air |  |
| 25 | 183.502 | 20.352 | 1.50839 |  |
| 26 | 292.6125 | 1.235 | air |  |
| 27 | 134.6489 | 15.13 | 1.50839 |  |
| 28 | 129.1992 | 17.518 | air |  |
| 29 | 188.6116 | 10 | 1.50839 |  |
| 30 | 106.797 | 33.285 | air |  |
| 31 | -183.1446 | 10 | 1.50839 |  |
| 32 | 181.7448 | 30.305 | air |  |
| 33 | -109.9511 | 10 | 1.50839 |  |
| 34 | 2233.067 | 27.463 | air |  |
| 35 | -293.9313 | 16.646 | 1.50839 |  |
| 36 | -195.3848 | 18.794 | air |  |
| 37 | -949.143 | 29.121 | 1.50839 |  |
| 38 | -188.4842 | 1 | air |  |
| 39 | 556.441 | 25.449 | 1.50839 |  |
| 40 | -538.4374 | 1 | air |  |
| 41 | 273.3248 | 33.195 | 1.50839 |  |
| 42 | -1188.618 | 21.595 | air |  |
| 43 | -226.4034 | 18 | 1.50839 |  |
| 44 | -416.9794 | 1 | air |  |
| 45 | 6123.337 | 28.673 | 1.50839 |  |
| 46 | -288.386 | 1 | air |  |
| 47 | 134.0866 | 33.282 | 1.50839 |  |
| 48 | 388.5834 | 1 | air |  |
| 49 | 126.7031 | 23.372 | 1.50839 |  |
| 50 | 224.8492 | 14.307 | air |  |
| 51 | 1302.616 | 48.207 | 1.50839 |  |
| 52 | 51.4547 | 13.419 | air |  |
| 53 | 49.0853 | 25.059 | 1.50839 |  |
| 54 | 524.5056 | 16.467 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.467 | mm | 0.066 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that it is between the two meniscus lenses L51 and L52, not where.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives 26.4 mm, the diameter of the exposure area or the diagonal of the slit.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.05 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
