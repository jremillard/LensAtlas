# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 21

- lens: US6867922B1/example-21
- source: US6867922B1
- example: Numerical Example 21, FIG. 64, in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 8 aspheric surfaces correct the rest, so 19 lenses are enough. The lenses are of quartz glass
and calcium fluoride, which keeps the colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602 and CaF2 1.5014.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 98.335 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 287.464 | 31.801 | SiO2 |  |
| 2 | -221.023 | 1.981 | air | asphere |
| 3 | 178.289 | 23.482 | SiO2 |  |
| 4 | 100.774 | 16.799 | air |  |
| 5 | 185.474 | 28.268 | SiO2 |  |
| 6 | -248.716 | 12.641 | air |  |
| 7 | -1830.438 | 15.601 | SiO2 |  |
| 8 | 118.144 | 13.34 | air |  |
| 9 | -672.129 | 12.203 | SiO2 |  |
| 10 | 128.731 | 22.26 | air | asphere |
| 11 | -128.312 | 12.613 | SiO2 | asphere |
| 12 | 260.849 | 63.688 | air |  |
| 13 | 1090.602 | 36.65 | CaF2 |  |
| 14 | -263.371 | 3.385 | air |  |
| 15 | 1451.653 | 34.659 | CaF2 |  |
| 16 | -321.128 | 1.422 | air |  |
| 17 | 500.707 | 28.672 | CaF2 | asphere |
| 18 | -961.818 | 1 | air |  |
| 19 | 199.015 | 57.083 | CaF2 |  |
| 20 | -507.319 | 51.127 | air |  |
| 21 | -267.052 | 14.311 | SiO2 |  |
| 22 | 232.559 | 30.137 | air |  |
| 23 | -158.226 | 11 | SiO2 | asphere |
| 24 | 221.812 | 17.262 | air |  |
| 25 | infinity | 19.227 | air | diaphragm |
| 26 | -714.808 | 23 | CaF2 |  |
| 27 | -191.62 | 38.957 | air | asphere |
| 28 | 2124.929 | 40.223 | CaF2 |  |
| 29 | -254.391 | 1 | air |  |
| 30 | 2531.83 | 22.743 | CaF2 | asphere |
| 31 | -476.179 | 1 | air |  |
| 32 | 141.233 | 50.77 | CaF2 |  |
| 33 | 550.246 | 3.129 | air |  |
| 34 | 117.089 | 43.874 | CaF2 |  |
| 35 | 271.65 | 6.116 | air |  |
| 36 | 392.644 | 18.787 | SiO2 |  |
| 37 | 83.993 | 6.558 | air |  |
| 38 | 86.609 | 47 | SiO2 | asphere |
| 39 | 316.957 | 37.896 | air |  |

SiO2 is fused silica with the index 1.5602; CaF2 is calcium fluoride with the index 1.5014.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.4160031 | 2.884143E-08 | 6.582259E-13 | -7.423743E-17 | 1.346767E-20 | -1.692505E-24 | 7.844268E-29 |
| 10 | -1.359457 | 1.735654E-07 | 1.154047E-12 | -1.526172E-15 | 1.015673E-18 | -5.010171E-22 | 4.485536E-26 |
| 11 | -0.2480087 | 4.977349E-08 | 3.201767E-12 | 1.930247E-16 | 1.184675E-18 | -2.420938E-22 | 2.859077E-26 |
| 17 | 0.5040159 | 8.56939E-10 | 2.159964E-14 | -1.113895E-17 | -2.193301E-22 | 7.842541E-27 | -4.643321E-31 |
| 23 | 0.1984249 | -2.580296E-08 | 5.027557E-12 | 2.016255E-16 | 3.503224E-20 | -5.218697E-24 | 2.670135E-28 |
| 27 | -0.02942081 | 1.540566E-10 | 6.050464E-13 | -9.832385E-18 | 5.668874E-21 | -5.021468E-25 | 2.055561E-29 |
| 30 | 10.78454 | -8.926844E-11 | -1.049507E-14 | -7.767053E-18 | 3.904718E-22 | -2.840378E-26 | 6.58493E-31 |
| 38 | -0.1504836 | -6.739257E-09 | -8.785331E-12 | -1.376541E-15 | -6.840122E-19 | 7.189611E-23 | -2.842751E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 37.896 | mm | 0.14 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the stop.
- Correction: for surface 17 the constant B is printed as -2.159964E-14. Without the minus sign the
  path difference falls from 17 waves to 0.04.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Magnification, numerical aperture and length are printed in the text for this group of examples.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.05 wavelength. A wrong digit would give much more.
- Rays from the edge of the picture: at the full aperture they meet within 0.9 micrometers (rms).
  The rounding of the table gives less than 0.1, so a small misprint may be left in an aspheric
  constant. No single digit explains it for sure.
- The table was read by an AI from the text of the patent and traced before it was taken.
