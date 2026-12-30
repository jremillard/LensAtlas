# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 4

- lens: US6867922B1/example-4
- source: US6867922B1
- example: Numerical Example 4, FIG. 10, in text.md
- type: lithography, lenses
- elements: 15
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
and 8 aspheric surfaces correct the rest, so 15 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 94.777 from surface 1.
- Stop: 44.3 behind surface 20, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -211.935 | 25.002 | SiO2 |  |
| 2 | -274.973 | 34.686 | air |  |
| 3 | 921.019 | 19.213 | SiO2 |  |
| 4 | -878.587 | 1.375 | air |  |
| 5 | 310.87 | 29.825 | SiO2 |  |
| 6 | -410.625 | 1 | air |  |
| 7 | 162.868 | 29.679 | SiO2 | asphere |
| 8 | 719.157 | 37.255 | air | asphere |
| 9 | -694.335 | 8 | SiO2 | asphere |
| 10 | 151.022 | 45.485 | air | asphere |
| 11 | -212.339 | 10.002 | SiO2 |  |
| 12 | 510.246 | 34.725 | air |  |
| 13 | -64.375 | 8 | SiO2 |  |
| 14 | 278.092 | 60.268 | air |  |
| 15 | 1463.988 | 43.61 | SiO2 |  |
| 16 | -189.7 | 1 | air |  |
| 17 | 5371.657 | 28.376 | SiO2 |  |
| 18 | -313.325 | 3.649 | air | asphere |
| 19 | 312.645 | 39.189 | SiO2 |  |
| 20 | 306.13 | 112.761 | air |  |
| 21 | 386.134 | 42.57 | SiO2 |  |
| 22 | -1353.684 | 65.759 | air |  |
| 23 | 210.713 | 45.92 | SiO2 | asphere |
| 24 | -7100.101 | 3.172 | air |  |
| 25 | 161.697 | 40.777 | SiO2 |  |
| 26 | 672.543 | 24.705 | air |  |
| 27 | -2434.07 | 10 | SiO2 |  |
| 28 | 257.881 | 1.113 | air |  |
| 29 | 203.124 | 37.891 | SiO2 | asphere |
| 30 | 2059.555 | 60.216 | air | asphere |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0.6495603 | 3.625859E-08 | 1.741255E-13 | -1.414452E-17 | 1.744975E-20 | 4.363123E-25 | 9.563679E-28 | -1.965524E-33 |
| 8 | 0 | 6.098222E-09 | -2.569543E-12 | 2.22599E-16 | 8.493683E-20 | 7.645759E-24 | -5.447221E-28 | -7.558589E-32 |
| 9 | 0 | -5.436344E-08 | 1.105804E-11 | 5.6673E-15 | -3.480729E-19 | -1.50162E-22 | 3.54545E-28 | 1.529071E-30 |
| 10 | 0.8962335 | 3.597303E-08 | 1.251516E-11 | 5.836732E-15 | 1.516663E-20 | -2.368293E-22 | 1.602413E-26 | -1.126581E-29 |
| 18 | 0.238481 | 1.556881E-08 | 1.578934E-13 | -7.37186E-19 | 1.581607E-22 | -1.625511E-26 | 8.891181E-31 | -1.806298E-35 |
| 23 | 0.05623844 | -1.32018E-08 | -4.292778E-13 | -8.709804E-18 | -3.927143E-23 | -6.738671E-27 | 2.324125E-31 | -7.43207E-36 |
| 29 | 0 | -5.31806E-08 | 5.31537E-12 | 4.059718E-16 | -3.209372E-20 | -6.309136E-24 | 1.135376E-27 | -5.838246E-32 |
| 30 | 0 | -2.730145E-08 | 6.579062E-12 | 7.288556E-17 | -3.648637E-19 | 8.493168E-23 | -9.227818E-27 | 4.009184E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 60.216 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 44.3 mm behind surface 20, so the stop is taken there.
- Correction: for surface 10 the constant G is printed as -126581e-029, so a digit and the point are
  lost. US6621555B1, a second patent with the same lens, prints -1.126581e-029. Rays from the middle
  to the edge of the picture then meet within 0.18 micrometers (rms) instead of 3.5. The rounding of
  the table alone gives 0.03.
- Correction: the thickness behind surface 29 is printed as 1.113, a repetition of the line above.
  US6621555B1 prints the same lens as its Example 3, with 37.891 there. That patent has other
  misprints in this table, so the lens is filed here.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
