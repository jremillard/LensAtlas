# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 18

- lens: US6867922B1/example-18
- source: US6867922B1
- example: Numerical Example 18, FIG. 55, in text.md
- type: lithography, lenses
- elements: 13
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
and 5 aspheric surfaces correct the rest, so 13 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 74.305 from surface 1.
- Stop: 19.7 behind surface 17, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 373.12 | 12.974 | SiO2 |  |
| 2 | 164.628 | 47.146 | air | asphere |
| 3 | -3359.229 | 32.768 | SiO2 |  |
| 4 | -218.105 | 86.869 | air |  |
| 5 | 2738.452 | 28.445 | SiO2 | asphere |
| 6 | -304.496 | 3.53 | air |  |
| 7 | 118.714 | 38.686 | SiO2 |  |
| 8 | 395.116 | 54.147 | air |  |
| 9 | -185.784 | 14.201 | SiO2 |  |
| 10 | 155.206 | 27.288 | air | asphere |
| 11 | -141.565 | 12.48 | SiO2 |  |
| 12 | 114.106 | 26.423 | air | asphere |
| 13 | -204.014 | 18.463 | SiO2 |  |
| 14 | -353.327 | 71.915 | air |  |
| 15 | -2046.298 | 46.133 | SiO2 |  |
| 16 | -200.916 | 1 | air |  |
| 17 | 890.257 | 38.648 | SiO2 |  |
| 18 | -337.058 | 124.746 | air |  |
| 19 | 444.27 | 35.791 | SiO2 | asphere |
| 20 | -539.937 | 1.293 | air |  |
| 21 | 156.861 | 56.316 | SiO2 |  |
| 22 | 493.741 | 60.723 | air |  |
| 23 | 162.767 | 17.902 | SiO2 |  |
| 24 | 87.061 | 4.114 | air |  |
| 25 | 74.355 | 33.695 | SiO2 |  |
| 26 | 171.271 | 29.999 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.151422E-08 | 2.635679E-12 | -4.629311E-17 | 1.256802E-22 | -5.255483E-25 | 8.024017E-29 |
| 5 | 402.2539 | 3.238513E-08 | 1.444575E-12 | -1.299191E-17 | -2.782533E-21 | 1.258182E-26 | 1.215906E-30 |
| 10 | 0 | 9.060021E-08 | 6.368879E-11 | 1.867166E-15 | 9.142776E-20 | 8.772362E-23 | -1.631989E-26 |
| 12 | 0 | 2.327945E-07 | -8.622504E-11 | 7.848182E-17 | 1.872815E-18 | -2.573162E-22 | 9.539079E-27 |
| 19 | 0 | -1.195187E-08 | -1.416116E-13 | -6.27882E-19 | -4.370204E-24 | -8.269803E-28 | -1.146333E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 29.999 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 19.7 mm behind surface 17, so the stop is taken there.
- Correction: the distance behind surface 3 is printed as 37.768; with 32.768 magnification and
  length are exactly as printed.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
