# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 9

- lens: US6867922B1/example-9
- source: US6867922B1
- example: Numerical Example 9, FIG. 25, in text.md
- type: lithography, lenses
- elements: 16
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
and 7 aspheric surfaces correct the rest, so 16 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 98.214 from surface 1.
- Stop: 70.9 behind surface 20, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.704 | SiO2 |  |
| 2 | -299.434 | 1 | air |  |
| 3 | 175 | 23.792 | SiO2 | asphere |
| 4 | infinity | 9.571 | air |  |
| 5 | 145.117 | 32.038 | SiO2 |  |
| 6 | 100 | 17.662 | air |  |
| 7 | infinity | 11 | SiO2 |  |
| 8 | 123.021 | 20.788 | air | asphere |
| 9 | -161.438 | 11 | SiO2 |  |
| 10 | 154.557 | 86.015 | air |  |
| 11 | infinity | 35.66 | SiO2 |  |
| 12 | -212.876 | 1 | air | asphere |
| 13 | 766.932 | 44.175 | SiO2 |  |
| 14 | -268.029 | 1 | air |  |
| 15 | 226.018 | 41.814 | SiO2 |  |
| 16 | -1378.93 | 63.794 | air |  |
| 17 | infinity | 11 | SiO2 |  |
| 18 | 167.725 | 28.903 | air | asphere |
| 19 | -181.282 | 11 | SiO2 |  |
| 20 | 151.497 | 109.955 | air |  |
| 21 | infinity | 26.211 | SiO2 |  |
| 22 | -281.746 | 1 | air | asphere |
| 23 | 270.807 | 44.763 | SiO2 |  |
| 24 | -760.019 | 61.715 | air |  |
| 25 | 272.524 | 29.142 | SiO2 | asphere |
| 26 | infinity | 1 | air |  |
| 27 | 160.854 | 31.901 | SiO2 |  |
| 28 | 490.918 | 1 | air |  |
| 29 | 150 | 47 | SiO2 |  |
| 30 | 139.001 | 12.403 | air |  |
| 31 | 464.315 | 23.386 | SiO2 | asphere |
| 32 | infinity | 45.394 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.765611E-08 | 3.857832E-13 | 2.140099E-17 | -7.657E-22 | 4.433241E-25 | -4.391693E-29 |
| 8 | 0 | 1.066079E-07 | 5.208923E-12 | 1.839063E-16 | 1.530801E-19 | 9.302962E-24 | -5.916181E-27 |
| 12 | 0 | 3.799718E-09 | 2.913747E-14 | -1.192573E-18 | 3.79018E-22 | -3.152611E-26 | 1.892071E-30 |
| 18 | 0 | -2.09322E-08 | -3.107989E-12 | -1.945659E-16 | -1.455401E-20 | 1.127026E-24 | -1.445302E-28 |
| 22 | 0 | 1.011214E-08 | 2.021265E-13 | 9.016095E-18 | 2.046099E-22 | 3.329047E-27 | 3.174893E-31 |
| 25 | 0 | -5.788514E-09 | -3.819654E-13 | 8.070465E-19 | -3.300433E-22 | 7.913976E-27 | -5.366459E-31 |
| 31 | 0 | -5.149679E-08 | -5.336959E-12 | 4.625129E-16 | -1.392531E-20 | 4.069475E-24 | -4.957972E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 45.394 | mm | 0.079 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 70.9 mm behind surface 20, so the stop is taken there.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
