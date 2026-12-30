# Projection lens for large panels with the g and h lines, 1.25 times larger, NA 0.1

- lens: US5903400A/embodiment-2
- source: US5903400A
- example: Second example embodiment, Table 2, in text.md
- type: lithography, lenses
- elements: 26
- surfaces: sphere
- materials: 3 glasses, index at 4 wavelengths
- configurations: 1
- object: finite
- magnification: -1.25
- numerical_aperture: 0.1
- wavelength_um: 0.4358
- reading: AI

## Description

A lens for the exposure of large plates such as displays, by Nikon. It makes the picture of the mask
1.25 times larger, with the two violet lines of a mercury lamp at the same time. Six groups of
lenses around a stop in the middle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The names of the glasses are made up. Their indices are printed for the g line (435.8 nm), the h
  line (404.7 nm), 440 nm and 400 nm.

## System

- Object at a distance of 80.0047 from surface 1.
- Stop: not marked. Surface 25 is the only plane surface in air, so it is taken as the stop.
- Numerical aperture at the object 0.125.
- Field: image heights up to 84.875.
- Wavelengths: 0.4358, 0.4047 um. The main one is 0.4358 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -412.35352 | 19.26608 | glass-3 |  |
| 2 | 430.98516 | 32.30568 | air |  |
| 3 | 2063.2 | 29.98012 | glass-2 |  |
| 4 | -312.99394 | 1 | air |  |
| 5 | 942.97507 | 35.8678 | glass-2 |  |
| 6 | -288.37844 | 1 | air |  |
| 7 | 326.19268 | 28.90845 | glass-2 |  |
| 8 | -2467.39 | 1 | air |  |
| 9 | 194.21009 | 26.42634 | glass-2 |  |
| 10 | 525.465 | 19.90635 | glass-3 |  |
| 11 | 109.44448 | 32.81576 | air |  |
| 12 | -345.36693 | 16.1044 | glass-3 |  |
| 13 | 384.45479 | 19.40948 | air |  |
| 14 | -218.85798 | 15.72642 | glass-2 |  |
| 15 | 133.89658 | 39.65972 | glass-3 |  |
| 16 | -300.37849 | 1 | air |  |
| 17 | 626.96811 | 20.04867 | glass-1 |  |
| 18 | -777.51216 | 1 | air |  |
| 19 | 355.01973 | 25.86642 | glass-1 |  |
| 20 | -381.38516 | 19.15024 | air |  |
| 21 | 214.44851 | 26.08293 | glass-1 |  |
| 22 | -333.3197 | 5.58691 | air |  |
| 23 | -270.00842 | 15 | glass-3 |  |
| 24 | 127.33352 | 73.32331 | air |  |
| 25 | infinity | 14.81846 | air | stop |
| 26 | -126.70531 | 15 | glass-3 |  |
| 27 | -386.02171 | 6.58498 | air |  |
| 28 | -283.13415 | 16.69358 | glass-3 |  |
| 29 | -191.77356 | 1 | air |  |
| 30 | 1243.26 | 25.59956 | glass-1 |  |
| 31 | -187.34367 | 1 | air |  |
| 32 | 485.36798 | 23.57629 | glass-1 |  |
| 33 | -386.75322 | 1 | air |  |
| 34 | 221.00682 | 23.73862 | glass-1 |  |
| 35 | 44718.25 | 1 | air |  |
| 36 | 239.244 | 30.90555 | glass-3 |  |
| 37 | -236.09997 | 15 | glass-2 |  |
| 38 | 153.10746 | 68.78341 | air |  |
| 39 | -228.71098 | 15 | glass-3 |  |
| 40 | 400 | 74.03416 | air |  |
| 41 | -111.26619 | 53.00319 | glass-3 |  |
| 42 | 1996.47 | 34.2347 | glass-2 |  |
| 43 | -237.89553 | 1 | air |  |
| 44 | 900.59956 | 34.227621 | glass-2 |  |
| 45 | -354.01277 | 1.000001 | air |  |
| 46 | 300 | 33.863591 | glass-2 |  |
| 47 | -2879.01 | 36.616001 | air |  |
| 48 | -506.96471 | 24.44737 | glass-3 |  |
| 49 | -2357.5 | 111.44106 | air |  |

| material | 0.4358 um | 0.4047 um | 0.44 um | 0.4 um |
|---|---|---|---|---|
| glass-1 | 1.480884 | 1.483290 | 1.480605 | 1.483701 |
| glass-2 | 1.595782 | 1.602686 | 1.594990 | 1.603891 |
| glass-3 | 1.603377 | 1.607780 | 1.602862 | 1.608531 |

Refractive index at each wavelength, from the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1.25 |  | 0.005 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 111.44106 | mm | 0.446 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it lies between the third and the fourth group of lenses, where this
  surface is.
- The text has a few broken numbers, repaired with the trace: an index 1.600000 of air, "312.980S2"
  for 312.98052 and "-2357.5B000111.44106" for -2357.50000 and 111.44106. Rows that show only one
  index have the glass with that index.
- With the h line the light on the axis has a path difference of 0.012 wavelength.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- Field: the radius of the exposure area is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
