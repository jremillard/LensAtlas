# Lithography lens for the i line (365 nm), NA 0.63

- lens: US5856884A/embodiment-2
- source: US5856884A
- example: Second embodiment, Table 2, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.63
- wavelength_um: 0.36501
- reading: AI

## Description

A lens for wafer steppers and scanners, by Nikon, for the ultraviolet light of a mercury lamp. It
makes the picture of the reticle five times smaller. Six groups of lenses of several kinds of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365.01 nm, the wavelength of the patent.

## System

- Object at a distance of 89.000239 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.126.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 674.00373 | 32.749962 | 1.612652 |  |
| 2 | 255.79099 | 15.824292 | air |  |
| 3 | 753.4891 | 29 | 1.615481 |  |
| 4 | -521.28348 | 0.5 | air |  |
| 5 | 1634.67363 | 25.707896 | 1.615481 |  |
| 6 | -430.94046 | 0.5 | air |  |
| 7 | 590.55768 | 30 | 1.615481 |  |
| 8 | 1245.94663 | 0.5 | air |  |
| 9 | 144.74344 | 30 | 1.615481 |  |
| 10 | 136.6954 | 16.290672 | air |  |
| 11 | 330.77405 | 34.1 | 1.488581 |  |
| 12 | -298.94551 | 3.957842 | air |  |
| 13 | 1054.54724 | 22 | 1.615481 |  |
| 14 | 97.21579 | 25.780456 | air |  |
| 15 | -270.01224 | 13 | 1.612652 |  |
| 16 | 177.77036 | 28.145297 | air |  |
| 17 | -114.05314 | 24.5 | 1.612652 |  |
| 18 | -969.66322 | 13.042605 | air |  |
| 19 | -270.14983 | 27.5 | 1.612652 |  |
| 20 | -162.64246 | 2.808063 | air |  |
| 21 | 1033.45954 | 33 | 1.615481 |  |
| 22 | -313.61572 | 11.340905 | air |  |
| 23 | -717.03864 | 33 | 1.615481 |  |
| 24 | -278.74616 | 0.5 | air |  |
| 25 | 282.2663 | 37.645466 | 1.615481 |  |
| 26 | -1691.07048 | 6.420389 | air |  |
| 27 | 184.25661 | 30.1 | 1.612652 |  |
| 28 | 381.79836 | 23.815612 | air |  |
| 29 | 449.16821 | 25 | 1.612652 |  |
| 30 | 116.03462 | 31.109623 | air |  |
| 31 | -199.58591 | 14 | 1.612652 |  |
| 32 | 242.26929 | 28.785121 | air |  |
| 33 | -118.70226 | 18 | 1.612652 |  |
| 34 | infinity | 2.53234 | air |  |
| 35 | infinity | 40.977494 | 1.488581 |  |
| 36 | -152.71264 | 19.258538 | air |  |
| 37 | infinity | 18.950092 | air | stop |
| 38 | infinity | 29.218958 | 1.615481 |  |
| 39 | -337.11944 | 0.5 | air |  |
| 40 | 587.85643 | 34.2 | 1.615481 |  |
| 41 | -770.21041 | 0.5 | air |  |
| 42 | 266.43515 | 41.845851 | 1.615481 |  |
| 43 | -911.74841 | 5.455335 | air |  |
| 44 | -514.54003 | 23 | 1.612652 |  |
| 45 | 202.47615 | 1.366649 | air |  |
| 46 | 195.96477 | 42.917563 | 1.615481 |  |
| 47 | -1525.42468 | 0.5 | air |  |
| 48 | 169.46376 | 30.027503 | 1.488581 |  |
| 49 | 444.15624 | 0.5 | air |  |
| 50 | 117.25085 | 33.2 | 1.488581 |  |
| 51 | 380.84073 | 4.89067 | air |  |
| 52 | 1129.12306 | 22.5 | 1.612652 |  |
| 53 | 73.08551 | 5.73197 | air |  |
| 54 | 92.01491 | 25.2 | 1.488581 |  |
| 55 | 883.78039 | 0.5 | air |  |
| 56 | 461.36832 | 15.267985 | 1.612652 |  |
| 57 | 82.82409 | 0.5 | air |  |
| 58 | 64.47353 | 23.334712 | 1.612652 |  |
| 59 | infinity | 19.499996 | air |  |

The number in the material column is the index at 365.01 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.63 |  | 0.0063 | printed | text |
| image | paraxial image behind the last surface of the table |  | 19.499996 | mm | 0.078 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 3 is printed as 733.4891. With 753.4891 the focal length of the
  first group is 301.826, printed 301.825, and the path difference is seven times smaller.
- Aperture: the numerical aperture 0.63 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 31.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
