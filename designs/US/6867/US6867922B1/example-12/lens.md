# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 12

- lens: US6867922B1/example-12
- source: US6867922B1
- example: Numerical Example 12, FIG. 34, in text.md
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
and 5 aspheric surfaces correct the rest, so 26 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100 from surface 1.
- Stop: 9.0 behind surface 39, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 763.804 | 16.049 | SiO2 |  |
| 2 | -469.191 | 0.1 | air |  |
| 3 | 203.77 | 24.476 | SiO2 | asphere |
| 4 | -641.97 | 0.1 | air |  |
| 5 | 119.26 | 11 | SiO2 |  |
| 6 | 92.02 | 22.304 | air |  |
| 7 | 502.773 | 11 | SiO2 |  |
| 8 | 129.649 | 23.277 | air | asphere |
| 9 | -196.636 | 11 | SiO2 | asphere |
| 10 | 209.045 | 28.905 | air |  |
| 11 | -167.151 | 13.779 | SiO2 |  |
| 12 | -219.66 | 0.1 | air |  |
| 13 | -1321.329 | 26.454 | SiO2 |  |
| 14 | -146.82 | 0.1 | air |  |
| 15 | 147.157 | 40.974 | SiO2 |  |
| 16 | -429.701 | 7.902 | air |  |
| 17 | -773.858 | 12.082 | SiO2 |  |
| 18 | -329.557 | 6.785 | air |  |
| 19 | -243.442 | 11 | SiO2 |  |
| 20 | 186.253 | 28.938 | air |  |
| 21 | -194.264 | 11 | SiO2 |  |
| 22 | 196.773 | 37.307 | air |  |
| 23 | -134.218 | 12.871 | SiO2 |  |
| 24 | -1172.511 | 13.767 | air |  |
| 25 | -298.586 | 22.347 | SiO2 |  |
| 26 | -179.413 | 0.1 | air |  |
| 27 | -10481.48 | 43.039 | SiO2 |  |
| 28 | -223.758 | 0.1 | air |  |
| 29 | 3482.244 | 42.189 | SiO2 |  |
| 30 | -296.976 | 0.1 | air |  |
| 31 | 204.855 | 60.135 | SiO2 |  |
| 32 | -2315.303 | 0.1 | air |  |
| 33 | 182.054 | 27.702 | SiO2 | asphere |
| 34 | 359.872 | 10.166 | air |  |
| 35 | 828.315 | 11.005 | SiO2 |  |
| 36 | 146.178 | 44.572 | air |  |
| 37 | -317.652 | 11 | SiO2 |  |
| 38 | 142.088 | 40.682 | air |  |
| 39 | -196.848 | 11 | SiO2 |  |
| 40 | 610.693 | 8.809 | air |  |
| 41 | 2057.736 | 24.233 | SiO2 |  |
| 42 | -278.801 | 0.1 | air |  |
| 43 | 606.192 | 33.247 | SiO2 |  |
| 44 | -282.084 | 50.656 | air |  |
| 45 | 333.953 | 30.963 | SiO2 |  |
| 46 | -1154.203 | 7.373 | air |  |
| 47 | 192.072 | 30.277 | SiO2 |  |
| 48 | 709.117 | 2.142 | air |  |
| 49 | 140.357 | 25.979 | SiO2 |  |
| 50 | 271.887 | 49.191 | air |  |
| 51 | 246.87 | 36.087 | SiO2 |  |
| 52 | 843.329 | 35.436 | air | asphere |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.160344E-10 | -8.173641E-13 | -1.847702E-17 | 4.021619E-21 | -2.340365E-25 | 0 |
| 8 | 0 | -2.925267E-08 | -4.791237E-12 | -1.125265E-15 | 2.851327E-19 | -7.149298E-23 | 5.496942E-27 |
| 9 | 0 | -2.893504E-08 | -2.541889E-13 | -6.29407E-16 | 3.161482E-19 | -7.755999E-23 | 6.72438E-27 |
| 33 | 0 | -1.243269E-09 | 9.266574E-15 | 1.75009E-18 | 1.684224E-22 | -4.123949E-27 | 7.154662E-31 |
| 52 | 0 | 7.000926E-08 | 1.194152E-11 | 6.581947E-17 | -3.532015E-19 | 9.339549E-23 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 35.436 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 9.0 mm behind surface 39, so the stop is taken there.
- Correction: for surface 8 the constant C is printed as -1.125265e-016. -1.125265E-15 is used. Rays
  from the middle to the edge of the picture then meet within 0.04 micrometers (rms) instead of 38.
  The rounding of the table alone gives 0.04.
- The last thickness is not printed. It is the printed length of 1130 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
