# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 20

- lens: US6867922B1/example-20
- source: US6867922B1
- example: Numerical Example 20, FIG. 61, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 7 aspheric surfaces correct the rest, so 17 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 98.214 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26.026 | SiO2 |  |
| 2 | -182.658 | 1 | air |  |
| 3 | -2698.945 | 14.661 | SiO2 |  |
| 4 | -306.331 | 1 | air |  |
| 5 | 274.751 | 13.789 | SiO2 | asphere |
| 6 | 949.145 | 1 | air |  |
| 7 | 273.833 | 11 | SiO2 |  |
| 8 | 140.49 | 17.638 | air |  |
| 9 | -582.89 | 11 | SiO2 |  |
| 10 | 207.947 | 18.628 | air | asphere |
| 11 | -226.022 | 11 | SiO2 |  |
| 12 | 235.468 | 73.861 | air |  |
| 13 | 826.269 | 32.989 | SiO2 |  |
| 14 | -232.749 | 1 | air |  |
| 15 | 480.682 | 30.232 | SiO2 | asphere |
| 16 | -377.116 | 1 | air |  |
| 17 | 350.466 | 27.974 | SiO2 |  |
| 18 | -547.948 | 58.535 | air |  |
| 19 | -577.129 | 11 | SiO2 |  |
| 20 | 159.547 | 20.289 | air |  |
| 21 | -210.322 | 11 | SiO2 |  |
| 22 | 127.412 | 106.55 | air | asphere |
| 23 | infinity | 28.4 | air | diaphragm |
| 24 | 1512.402 | 26.036 | SiO2 |  |
| 25 | -336.438 | 4.111 | air | asphere |
| 26 | 291.888 | 38.182 | SiO2 |  |
| 27 | -1333.617 | 109.565 | air |  |
| 28 | 243.299 | 38.039 | SiO2 | asphere |
| 29 | -1496.216 | 1 | air |  |
| 30 | 160.404 | 31.231 | SiO2 |  |
| 31 | 423.056 | 1 | air |  |
| 32 | 120 | 40.969 | SiO2 |  |
| 33 | 122.677 | 3.894 | air |  |
| 34 | 137.16 | 39.075 | SiO2 |  |
| 35 | 94.932 | 39.112 | air | asphere |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 3.967358E-08 | -3.864245E-12 | 3.966438E-17 | -3.558419E-20 | 7.378869E-24 | -5.305032E-28 |
| 10 | 0 | 1.997893E-07 | -1.002364E-11 | -7.614655E-16 | -1.60915E-19 | 5.840329E-23 | -5.965041E-27 |
| 15 | 0 | 3.455575E-09 | -7.722473E-13 | 1.315998E-17 | -2.730036E-22 | 1.226431E-26 | -5.374728E-31 |
| 22 | 0 | -1.853322E-08 | -9.221953E-12 | 1.109905E-16 | 3.582375E-20 | -5.440508E-24 | 1.859686E-28 |
| 25 | 0 | 1.081702E-08 | 2.252523E-13 | 4.02252E-18 | 3.297878E-23 | -4.516028E-28 | 1.86197E-32 |
| 28 | 0 | -6.543627E-09 | -4.416705E-13 | -4.129965E-18 | -1.173134E-22 | 2.636446E-27 | -2.053727E-31 |
| 35 | 0 | 2.039958E-07 | 1.023185E-12 | -2.445114E-15 | -2.255754E-18 | 3.09613E-22 | -1.399174E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 39.112 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the stop.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Magnification, numerical aperture and length are printed in the text for this group of examples.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- Rays from the edge of the picture: at the full aperture they meet within 0.8 micrometers (rms).
  The rounding of the table gives less than 0.1, so a small misprint may be left in an aspheric
  constant. No single digit explains it for sure.
- The table was read by an AI from the text of the patent and traced before it was taken.
