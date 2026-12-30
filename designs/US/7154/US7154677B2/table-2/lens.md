# Lithography lens for 248 nm, NA 0.75, 2 aspheric surfaces

- lens: US7154677B2/table-2
- source: US7154677B2
- example: Table 2, FIG. 3, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.24838
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 30 lenses, all of quartz glass. The aspheric surfaces sit where the
beam is narrow or where the lenses are small, because small aspheric surfaces are easier to make and
to test.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.38 nm, the wavelength of the patent: SiO2 1.50838.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 48.6148 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.605.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -140.92104 | 7 | SiO2 |  |
| 2 | -4944.48962 | 4.519 | air |  |
| 3 | -985.90856 | 16.4036 | SiO2 |  |
| 4 | -191.79393 | 0.75 | air |  |
| 5 | 18376.81346 | 16.588 | SiO2 |  |
| 6 | -262.28779 | 0.75 | air |  |
| 7 | 417.82018 | 21.131 | SiO2 |  |
| 8 | -356.76055 | 0.75 | air |  |
| 9 | 185.38468 | 23.3034 | SiO2 |  |
| 10 | -1198.6155 | 0.75 | air | asphere |
| 11 | 192.1395 | 11.8744 | SiO2 |  |
| 12 | 101.1561 | 27.6353 | air |  |
| 13 | -404.17514 | 7 | SiO2 |  |
| 14 | 129.70591 | 24.1893 | air |  |
| 15 | -235.98146 | 7.0584 | SiO2 |  |
| 16 | -203.8845 | 0.75 | air |  |
| 17 | -241.72595 | 7 | SiO2 |  |
| 18 | 196.25453 | 33.3115 | air |  |
| 19 | -122.14995 | 7 | SiO2 |  |
| 20 | -454.65265 | 10.884 | air | asphere |
| 21 | -263.01247 | 22.6024 | SiO2 |  |
| 22 | -149.71102 | 1.6818 | air |  |
| 23 | -23862.31899 | 43.268 | SiO2 |  |
| 24 | -166.87798 | 0.75 | air |  |
| 25 | 340.3767 | 44.9408 | SiO2 |  |
| 26 | -355.50943 | 0.75 | air |  |
| 27 | 160.11879 | 41.8646 | SiO2 |  |
| 28 | 4450.50491 | 0.75 | air |  |
| 29 | 172.51429 | 14.8261 | SiO2 |  |
| 30 | 116.8849 | 35.91 | air |  |
| 31 | -395.46894 | 7 | SiO2 |  |
| 32 | 178.01469 | 28.001 | air |  |
| 33 | -176.03301 | 7 | SiO2 |  |
| 34 | 188.41213 | 36.7224 | air |  |
| 35 | -112.4382 | 7.0059 | SiO2 |  |
| 36 | 683.4233 | 17.144 | air |  |
| 37 | -350.01763 | 19.1569 | SiO2 |  |
| 38 | -194.58551 | 0.7514 | air |  |
| 39 | -8249.50149 | 35.3656 | SiO2 |  |
| 40 | -213.8882 | 0.75 | air |  |
| 41 | 657.56358 | 31.3375 | SiO2 |  |
| 42 | -428.74102 | 0 | air |  |
| 43 | infinity | 2.842 | air |  |
| 44 | infinity | 0 | air | diaphragm |
| 45 | 820.30582 | 27.7457 | SiO2 |  |
| 46 | -520.84842 | 18.4284 | air |  |
| 47 | 330.19065 | 37.7586 | SiO2 |  |
| 48 | -672.92481 | 23.8692 | air |  |
| 49 | -233.67936 | 10 | SiO2 |  |
| 50 | -538.42627 | 10.4141 | air |  |
| 51 | -340.26626 | 21.8583 | SiO2 |  |
| 52 | -224.85666 | 0.75 | air |  |
| 53 | 146.87143 | 34.5675 | SiO2 |  |
| 54 | 436.70958 | 0.75 | air |  |
| 55 | 135.52861 | 29.8244 | SiO2 |  |
| 56 | 284.57463 | 18.9234 | air |  |
| 57 | -7197.04545 | 11.8089 | SiO2 |  |
| 58 | 268.01973 | 0.75 | air |  |
| 59 | 100.56453 | 27.8623 | SiO2 |  |
| 60 | 43.02551 | 2.0994 | air |  |
| 61 | 42.30652 | 30.9541 | SiO2 |  |
| 62 | 262.65551 | 1.9528 | air |  |
| 63 | infinity | 12 | air |  |

SiO2 is fused silica with the index 1.50838.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 173.37407 | 1.5292522E-08 | 1.8756271E-12 | -4.0702661E-17 | 2.6176919E-20 | -3.6300252E-24 | 4.2405765E-28 |
| 20 | 3.6949981 | 2.0355563E-08 | -2.2884234E-12 | -2.3852614E-17 | -1.9091022E-20 | 2.7737562E-24 | -2.9709625E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says 193.3 nm in one place and 248 nm in another. All lenses are of quartz glass, and
  only its index at 248.38 nm gives the reduction of four and an image at the wafer.
- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 32 mm gives the printed length of 1000 mm from mask to wafer.
- The index of the glass is not printed. The usual values for this wavelength are used, and they
  give the right image.
- A gas is not named in this table, so air is taken.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed diagonal of the image field is 27.21 mm. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.07 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
