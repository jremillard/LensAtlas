# Lithography lens for 248 nm, NA 0.6

- lens: US5831770A/embodiment-1
- source: US5831770A
- example: First embodiment, Table 1, in text.md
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

- Object at a distance of 95.002 from surface 1.
- Stop: 11.5815 behind surface 36, the middle of the space.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 644.7879 | 10 | 1.50839 |  |
| 2 | 332.4125 | 5.236 | air |  |
| 3 | 489.4379 | 22.153 | 1.50839 |  |
| 4 | -343.9589 | 1 | air |  |
| 5 | 300.6049 | 21.654 | 1.50839 |  |
| 6 | -754.9399 | 1 | air |  |
| 7 | 210.3952 | 21.411 | 1.50839 |  |
| 8 | -10084.177 | 1 | air |  |
| 9 | 168.8944 | 12.667 | 1.50839 |  |
| 10 | 91.8488 | 25.761 | air |  |
| 11 | 2506.147 | 11.953 | 1.50839 |  |
| 12 | 113.1104 | 26.722 | air |  |
| 13 | -205.9002 | 10 | 1.50839 |  |
| 14 | 203.1437 | 25.66 | air |  |
| 15 | -107.1775 | 12.552 | 1.50839 |  |
| 16 | -1383.124 | 13.743 | air |  |
| 17 | -199.1651 | 18.849 | 1.50839 |  |
| 18 | -146.9585 | 1 | air |  |
| 19 | 1633.508 | 36.177 | 1.50839 |  |
| 20 | -193.2242 | 1 | air |  |
| 21 | 413.9511 | 37.469 | 1.50839 |  |
| 22 | -357.2763 | 1 | air |  |
| 23 | 354.2471 | 30.129 | 1.50839 |  |
| 24 | -861.1354 | 1 | air |  |
| 25 | 212.5816 | 26.345 | 1.50839 |  |
| 26 | 356.7634 | 2.859 | air |  |
| 27 | 143.8041 | 17.274 | 1.50839 |  |
| 28 | 124.1645 | 13.618 | air |  |
| 29 | 180.7435 | 16.532 | 1.50839 |  |
| 30 | 112.4036 | 32.761 | air |  |
| 31 | -167.6385 | 10 | 1.50839 |  |
| 32 | 213.1012 | 28.093 | air |  |
| 33 | -117.6042 | 14.657 | 1.50839 |  |
| 34 | 5213.975 | 17.248 | air |  |
| 35 | -276.3001 | 16.851 | 1.50839 |  |
| 36 | -195.8018 | 23.163 | air |  |
| 37 | -922.636 | 28.973 | 1.50839 |  |
| 38 | -185.4831 | 1 | air |  |
| 39 | 494.8513 | 30 | 1.50839 |  |
| 40 | -807.7331 | 1 | air |  |
| 41 | 332.863 | 35.786 | 1.50839 |  |
| 42 | -479.989 | 12.295 | air |  |
| 43 | -258.4556 | 18 | 1.50839 |  |
| 44 | -912.7617 | 1 | air |  |
| 45 | 317.7747 | 35.863 | 1.50839 |  |
| 46 | -508.2967 | 1 | air |  |
| 47 | 138.8578 | 27.975 | 1.50839 |  |
| 48 | 275.8559 | 1 | air |  |
| 49 | 130.7218 | 39.838 | 1.50839 |  |
| 50 | 256.2264 | 9.31 | air |  |
| 51 | 1265.876 | 36.609 | 1.50839 |  |
| 52 | 50.0034 | 13.611 | air |  |
| 53 | 50.0565 | 22.273 | 1.50839 |  |
| 54 | 1595.011 | 20.93 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 20.93 | mm | 0.084 | printed | last thickness of the table |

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
