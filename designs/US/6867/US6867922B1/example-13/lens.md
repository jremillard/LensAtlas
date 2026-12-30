# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 13

- lens: US6867922B1/example-13
- source: US6867922B1
- example: Numerical Example 13, FIG. 37, in text.md
- type: lithography, lenses
- elements: 26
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
and 3 aspheric surfaces correct the rest, so 26 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 110.304 from surface 1.
- Stop: 2.9 behind surface 40, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 566.117 | 17.071 | SiO2 |  |
| 2 | -537.616 | 0.1 | air |  |
| 3 | 297.012 | 18.535 | SiO2 |  |
| 4 | -1396.028 | 0.1 | air |  |
| 5 | 210.121 | 20.634 | SiO2 |  |
| 6 | -2473.292 | 0.1 | air |  |
| 7 | 208.468 | 14.229 | SiO2 |  |
| 8 | 102.59 | 22.179 | air |  |
| 9 | -464.515 | 11 | SiO2 |  |
| 10 | 158.021 | 17.175 | air |  |
| 11 | -243.314 | 11 | SiO2 |  |
| 12 | 266.77 | 15.357 | air |  |
| 13 | -215.829 | 23.557 | SiO2 |  |
| 14 | -165.736 | 0.187 | air |  |
| 15 | -405.435 | 14.47 | SiO2 |  |
| 16 | -184.258 | 0.902 | air |  |
| 17 | 138.856 | 29.436 | SiO2 |  |
| 18 | -1241.175 | 0.159 | air |  |
| 19 | 814.292 | 12.155 | SiO2 | asphere |
| 20 | 171.534 | 30.877 | air |  |
| 21 | -137.721 | 11 | SiO2 | asphere |
| 22 | 204.947 | 33.998 | air |  |
| 23 | -139.849 | 11 | SiO2 |  |
| 24 | -1002.418 | 13.925 | air |  |
| 25 | -260.84 | 19.096 | SiO2 |  |
| 26 | -173.471 | 0.1 | air |  |
| 27 | -3848.952 | 39.207 | SiO2 |  |
| 28 | -218.919 | 0.1 | air |  |
| 29 | 1602.82 | 40.346 | SiO2 |  |
| 30 | -320.667 | 0.1 | air |  |
| 31 | 211.142 | 59.058 | SiO2 |  |
| 32 | -1777.34 | 1.773 | air |  |
| 33 | 206.544 | 28.127 | SiO2 |  |
| 34 | 468.888 | 14.67 | air |  |
| 35 | 759.016 | 11 | SiO2 |  |
| 36 | 144.572 | 46.208 | air |  |
| 37 | -241.701 | 11.286 | SiO2 |  |
| 38 | 165.416 | 39.537 | air |  |
| 39 | -196.712 | 11 | SiO2 |  |
| 40 | 745.364 | 7.842 | air |  |
| 41 | -16420.189 | 26.08 | SiO2 |  |
| 42 | -241.902 | 0.1 | air |  |
| 43 | 652.031 | 33.185 | SiO2 |  |
| 44 | -318.59 | 47.429 | air |  |
| 45 | 354.585 | 38.707 | SiO2 |  |
| 46 | -930.788 | 7.713 | air |  |
| 47 | 222.294 | 32.201 | SiO2 |  |
| 48 | 1018.237 | 1.352 | air |  |
| 49 | 178.026 | 38.963 | SiO2 | asphere |
| 50 | 1081.47 | 50.36 | air |  |
| 51 | 1050.015 | 55.018 | SiO2 |  |
| 52 | -734.877 | 29.992 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 19 | 0 | 5.037018E-09 | 1.095799E-12 | -1.919844E-16 | 9.264552E-20 | -1.693773E-23 | 1.302335E-27 |
| 21 | 0 | 5.898908E-10 | -3.30026E-13 | 3.428525E-16 | -1.77374E-19 | 3.958228E-23 | -3.245096E-27 |
| 49 | 0 | -1.190613E-08 | -6.346279E-13 | -2.514328E-17 | -6.781741E-22 | -2.825622E-26 | 5.127567E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 29.992 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 2.9 mm behind surface 40, so the stop is taken there.
- Correction: the distance behind surface 34 is printed as 11.670; 14.670 is used. The radius of
  surface 16 is printed as -184258, without a decimal point; -184.258 is used. With both,
  magnification and length are exactly as printed.
- Three indices and the radius of surface 9 are misread in the text (1.16020, 1.55020 and similar
  for 1.56020; -464515 for -464.515).
- The last thickness is not printed. It is the printed length of 1130 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
