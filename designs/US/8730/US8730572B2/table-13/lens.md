# Projection objective for lithography at 193 nm, 24 lenses and 2 mirrors, NA 1.3 in water

- lens: US8730572B2/table-13
- source: US8730572B2
- example: Table 13 in text.md
- type: lithography, lenses and mirrors
- elements: 26
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.3
- wavelength_um: 0.193
- reading: AI

## Description

Lens for printing the finest structures of chips. It images a mask onto a wafer, four times smaller,
with light of 193 nm and water between the last lens and the wafer. By Carl Zeiss SMT GmbH, from the
patent "Catadioptric projection objective" (figure 13). A first group of lenses makes an
intermediate image, two concave mirrors that face each other image it once more, and a last group of
lenses images it onto the wafer. All parts share one straight axis. 24 lenses of fused silica and 2
mirrors, 12 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are for 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 35 from surface 1.
- Stop: surface 45.
- Numerical aperture at the object 0.325.
- Field: object heights up to 65.
- Image: surface 52, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 186.586828 | 23.414502 | 1.5607857 | fused silica, semi-diameter 83.982 |
| 2 | even asphere | 597.259215 | 10.26813 | air | semi-diameter 84.106 |
| 3 | sphere | 246.448938 | 35.48684 | 1.5607857 | fused silica, semi-diameter 87.131 |
| 4 | sphere | -495.470793 | 0.999999 | air | semi-diameter 86.762 |
| 5 | sphere | 174.29392 | 12 | 1.5607857 | fused silica, semi-diameter 82.318 |
| 6 | sphere | 105.886625 | 42.974925 | air | semi-diameter 75.746 |
| 7 | sphere | 298.014263 | 30.569503 | 1.5607857 | fused silica, semi-diameter 77.754 |
| 8 | sphere | -362.490174 | 0.999996 | air | semi-diameter 77.303 |
| 9 | sphere | 197.585289 | 26.9647 | 1.5607857 | fused silica, semi-diameter 72.92 |
| 10 | sphere | 115.191376 | 6.433657 | air | semi-diameter 64.383 |
| 11 | sphere | 87.197031 | 33.092701 | 1.5607857 | fused silica, semi-diameter 63.668 |
| 12 | even asphere | -21177.81881 | 11.342683 | air | semi-diameter 59.87 |
| 13 | even asphere | 170.163316 | 22.577563 | 1.5607857 | fused silica, semi-diameter 53.888 |
| 14 | sphere | -397.634502 | 6.245625 | air | semi-diameter 50.153 |
| 15 | sphere | -329.557796 | 25.65494 | 1.5607857 | fused silica, semi-diameter 46.008 |
| 16 | sphere | -440.379282 | 27.044628 | air | semi-diameter 48.461 |
| 17 | sphere | -57.443645 | 14.999995 | 1.5607857 | fused silica, semi-diameter 48.693 |
| 18 | sphere | -75.393191 | 18.813359 | air | semi-diameter 56.902 |
| 19 | sphere | -65.427115 | 14.999993 | 1.5607857 | fused silica, semi-diameter 58.809 |
| 20 | sphere | -85.530419 | 0.099998 | air | semi-diameter 69.648 |
| 21 | even asphere | -227.629071 | 32.632252 | 1.5607857 | fused silica, semi-diameter 78.348 |
| 22 | sphere | -113.134147 | 273.116577 | air | semi-diameter 82.743 |
| 23 | even asphere | -185.855248 | -233.116577 | mirror | semi-diameter 152.166 |
| 24 | even asphere | 187.338489 | 273.423654 | mirror | semi-diameter 143.116 |
| 25 | sphere | 277.370431 | 23.120389 | 1.5607857 | fused silica, semi-diameter 85.671 |
| 26 | sphere | 1042.417218 | 0.999997 | air | semi-diameter 83.965 |
| 27 | sphere | 232.607011 | 22.047511 | 1.5607857 | fused silica, semi-diameter 81.953 |
| 28 | sphere | 681.476699 | 7.231337 | air | semi-diameter 79.179 |
| 29 | sphere | -4285.293249 | 15 | 1.5607857 | fused silica, semi-diameter 78.599 |
| 30 | even asphere | 110.856061 | 30.36008 | air | semi-diameter 72.288 |
| 31 | sphere | -2955.113107 | 12 | 1.5607857 | fused silica, semi-diameter 71.211 |
| 32 | sphere | 119.488431 | 40.054646 | air | semi-diameter 69.309 |
| 33 | sphere | -194.926507 | 10 | 1.5607857 | fused silica, semi-diameter 71.047 |
| 34 | even asphere | -199.009301 | 0.999987 | air | semi-diameter 77.318 |
| 35 | even asphere | 7009.414576 | 51.207677 | 1.5607857 | fused silica, semi-diameter 80.754 |
| 36 | sphere | -165.020018 | 1 | air | semi-diameter 95.379 |
| 37 | sphere | -367.692901 | 34.170188 | 1.5607857 | fused silica, semi-diameter 103.911 |
| 38 | sphere | -197.86104 | 1 | air | semi-diameter 110.595 |
| 39 | sphere | -660.167042 | 61.861902 | 1.5607857 | fused silica, semi-diameter 118.204 |
| 40 | sphere | -205.342177 | 1 | air | semi-diameter 126.012 |
| 41 | even asphere | 465.895739 | 25.776885 | 1.5607857 | fused silica, semi-diameter 126.361 |
| 42 | sphere | -2628.836635 | 0.099011 | air | semi-diameter 125.541 |
| 43 | sphere | 8527.260833 | 40.948445 | 1.5607857 | fused silica, semi-diameter 125.078 |
| 44 | even asphere | -271.386413 | 0 | air | semi-diameter 124.177 |
| 45 | sphere | infinity | 0 | air | stop, semi-diameter 112.927 |
| 46 | sphere | 243.774903 | 41.095341 | 1.5607857 | fused silica, semi-diameter 107.874 |
| 47 | even asphere | -3313.940195 | 1 | air | semi-diameter 104.66 |
| 48 | sphere | 83.350349 | 42.069771 | 1.5607857 | fused silica, semi-diameter 73.803 |
| 49 | sphere | 208.118275 | 1 | air | semi-diameter 66.123 |
| 50 | sphere | 55.435689 | 36.911372 | 1.5607857 | fused silica, semi-diameter 44.754 |
| 51 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 22.888 |
| 52 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 5.14E-08 | -3.8E-14 | -1.94E-18 | 4.21E-21 | -7.98E-25 | 6.31E-29 | -2.12E-34 | -1.42E-37 |
| 12 | 0 | 2.47E-07 | 3.12E-11 | -4.32E-15 | 1.9E-18 | -1.98E-22 | 2.16E-26 | -3.06E-31 | 4.4E-34 |
| 13 | 0 | 6.72E-08 | 2.44E-11 | 1.29E-15 | 3.61E-19 | 5.61E-22 | -4.89E-26 | 1.03E-30 | 5.75E-34 |
| 21 | 0 | -1.49E-08 | 5.94E-13 | -3.47E-17 | -4.54E-22 | -1.73E-25 | 3.64E-29 | -2.29E-33 | 1.51E-37 |
| 23 | -0.4498 | 0 | -6.07E-16 | -1.49E-19 | 7.27E-24 | -4.02E-28 | 9.03E-33 | -7.65E-38 | -5.25E-43 |
| 24 | -0.304978 | 0 | -4.92E-15 | 4.31E-20 | -3.35E-23 | 2.63E-27 | -1.39E-31 | 3.83E-36 | -4.49E-41 |
| 30 | 0 | -2.2E-07 | -1.47E-11 | -6.27E-17 | -7.88E-20 | 3.08E-23 | -5.95E-27 | 6.01E-31 | -2.86E-35 |
| 34 | 0 | 1.5E-07 | 1.13E-11 | 5.33E-16 | 5.07E-21 | -4.57E-24 | -2.28E-28 | -1.86E-32 | 1.72E-35 |
| 35 | 0 | -9.41E-08 | -6.32E-13 | -4.1E-17 | -1.21E-20 | -2.81E-24 | 8.14E-29 | 5.3E-33 | -2.48E-36 |
| 41 | 0 | -6.08E-08 | -6.68E-14 | 9.32E-17 | 1.98E-21 | -8.05E-26 | 9.24E-32 | -1.69E-34 | 6.17E-39 |
| 44 | 0 | -7.09E-09 | 4.04E-13 | 2.36E-17 | 5.85E-22 | -5.55E-26 | 6.24E-30 | -3.15E-34 | 5.34E-39 |
| 47 | 0 | -6.42E-08 | 4.46E-12 | -2.33E-16 | 1.6E-20 | -7.22E-25 | 1.37E-29 | 3.59E-34 | -9.82E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 13 in text.md |
| h | height of the image | chief ray from the object height 65, printed as semi-diameter of the image | 16.254 | mm | 0.02 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.02 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.
