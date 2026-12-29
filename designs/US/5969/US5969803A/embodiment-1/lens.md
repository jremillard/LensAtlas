# Lithography lens for 248 nm, NA 0.6

- lens: US5969803A/embodiment-1
- source: US5969803A
- example: First embodiment, Table 1, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Four groups of lenses, all of
fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 92.999153 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 487.09105 | 15.892489 | 1.508379 |  |
| 2 | 301.00614 | 7.897242 | air |  |
| 3 | 486.79059 | 21.805761 | 1.508379 |  |
| 4 | -368.41049 | 1.298876 | air |  |
| 5 | 340.1505 | 21.562899 | 1.508379 |  |
| 6 | -606.00292 | 1.333304 | air |  |
| 7 | 287.07548 | 21.350347 | 1.508379 |  |
| 8 | infinity | 2.883904 | air |  |
| 9 | 225.35169 | 20.352133 | 1.508379 |  |
| 10 | -1279.78956 | 0.5 | air |  |
| 11 | infinity | 12.5 | 1.508379 |  |
| 12 | 83.69915 | 19.563556 | air |  |
| 13 | -581.88932 | 11 | 1.508379 |  |
| 14 | 119.62709 | 20.626759 | air |  |
| 15 | -138.0834 | 12.5 | 1.508379 |  |
| 16 | infinity | 20.147075 | air |  |
| 17 | -189.97235 | 12.5 | 1.508379 |  |
| 18 | infinity | 5.756002 | air |  |
| 19 | -448.27193 | 19.796294 | 1.508379 |  |
| 20 | -185.83886 | 0.500391 | air |  |
| 21 | 1188.90184 | 27.652354 | 1.508379 |  |
| 22 | -245.34693 | 0.513616 | air |  |
| 23 | 541.85415 | 30.699496 | 1.508379 |  |
| 24 | -308.13518 | 0.5 | air |  |
| 25 | 1603.53579 | 18.590243 | 1.508379 |  |
| 26 | -647.5166 | 0.5 | air |  |
| 27 | 319.9095 | 21.850221 | 1.508379 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | 189.11116 | 29.678177 | 1.508379 |  |
| 30 | -1305.76416 | 0.5 | air |  |
| 31 | infinity | 15 | 1.508379 |  |
| 32 | 284.58304 | 8.252965 | air |  |
| 33 | infinity | 12.5 | 1.508379 |  |
| 34 | 132.54704 | 23.813045 | air |  |
| 35 | -181.48826 | 12.5 | 1.508379 |  |
| 36 | 185.73563 | 27.365292 | air |  |
| 37 | -120.28443 | 12.5 | 1.508379 |  |
| 38 | infinity | 16.948283 | air |  |
| 39 | -289.66928 | 19.62677 | 1.508379 |  |
| 40 | -167.05438 | 18.247935 | air |  |
| 41 | infinity | 16.746374 | air | stop |
| 42 | -2544.99909 | 25.778251 | 1.508379 |  |
| 43 | -275.55398 | 0.500101 | air |  |
| 44 | 2620.83004 | 37 | 1.508379 |  |
| 45 | -259.57582 | 0.5 | air |  |
| 46 | 356.94647 | 18 | 1.508379 |  |
| 47 | 225.51496 | 9.132565 | air |  |
| 48 | 325.19248 | 37.859082 | 1.508379 |  |
| 49 | -484.35641 | 0.5 | air |  |
| 50 | 146.81336 | 42.495143 | 1.508379 |  |
| 51 | 551.59386 | 0.5 | air |  |
| 52 | 119.86933 | 26.207416 | 1.508379 |  |
| 53 | 172.25963 | 0.5 | air |  |
| 54 | 129.87879 | 18.002139 | 1.508379 |  |
| 55 | 144.60889 | 18.080609 | air |  |
| 56 | 387.53161 | 12.859402 | 1.508379 |  |
| 57 | 64.84873 | 12.234875 | air |  |
| 58 | 124.95076 | 22.804725 | 1.508379 |  |
| 59 | -908.62073 | 5.111518 | air |  |
| 60 | infinity | 10 | 1.508379 |  |
| 61 | 73.53635 | 0.5 | air |  |
| 62 | 52.54759 | 27.183222 | 1.508379 |  |
| 63 | infinity | 16.999911 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.999911 | mm | 0.068 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 47 is printed as 255.51496 and the thickness of surface 54 as
  19.002139. With 225.51496 and 18.002139 the magnification and the image are right and the path
  difference falls to a few hundredths of a wavelength.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 26.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
