# Projection objective for lithography at 193 nm, 22 lenses and 2 mirrors, NA 1.35 in water

- lens: US8730572B2/table-16
- source: US8730572B2
- example: Table 16 in text.md
- type: lithography, lenses and mirrors
- elements: 24
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.35
- wavelength_um: 0.193
- reading: AI

## Description

Lens for printing the finest structures of chips. It images a mask onto a wafer, four times smaller,
with light of 193 nm and water between the last lens and the wafer. By Carl Zeiss SMT GmbH, from the
patent "Catadioptric projection objective" (figure 16). A first group of lenses makes an
intermediate image, two concave mirrors that face each other image it once more, and a last group of
lenses images it onto the wafer. All parts share one straight axis. 22 lenses of fused silica and 2
mirrors, 13 aspheric surfaces.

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
- Stop: surface 41.
- Numerical aperture at the object 0.3375.
- Field: object heights up to 65.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 203.096237 | 51.348217 | 1.5607857 | fused silica, semi-diameter 84.153 |
| 2 | even asphere | -1160.222766 | 0.099783 | air | semi-diameter 85.288 |
| 3 | sphere | 181.493677 | 43.475858 | 1.5607857 | fused silica, semi-diameter 86.58 |
| 4 | sphere | -341.925526 | 1.005485 | air | semi-diameter 84.893 |
| 5 | sphere | -403.858869 | 11.999746 | 1.5607857 | fused silica, semi-diameter 83.592 |
| 6 | sphere | 109.657938 | 15.898981 | air | semi-diameter 74.771 |
| 7 | sphere | 164.368819 | 44.721199 | 1.5607857 | fused silica, semi-diameter 76.185 |
| 8 | sphere | 77645.0807 | 1 | air | semi-diameter 75.386 |
| 9 | sphere | 95.919438 | 11.999975 | 1.5607857 | fused silica, semi-diameter 73.703 |
| 10 | sphere | 80.656102 | 5.826329 | air | semi-diameter 67.839 |
| 11 | sphere | 79.189771 | 47.039779 | 1.5607857 | fused silica, semi-diameter 68.939 |
| 12 | even asphere | -561.553393 | 0.099927 | air | semi-diameter 64.509 |
| 13 | even asphere | 139.074465 | 29.669365 | 1.5607857 | fused silica, semi-diameter 60.109 |
| 14 | sphere | -351.160951 | 9.311808 | air | semi-diameter 53.957 |
| 15 | sphere | -473.600856 | 10 | 1.5607857 | fused silica, semi-diameter 43.672 |
| 16 | sphere | 620.385225 | 33.601754 | air | semi-diameter 45.134 |
| 17 | sphere | -52.784435 | 14.999981 | 1.5607857 | fused silica, semi-diameter 46.152 |
| 18 | sphere | -74.212989 | 1.001764 | air | semi-diameter 56.339 |
| 19 | even asphere | -209.153453 | 84.778236 | 1.5607857 | fused silica, semi-diameter 63.352 |
| 20 | sphere | -130.926715 | 255.559533 | air | semi-diameter 85.589 |
| 21 | even asphere | -187.311637 | -215.559533 | mirror | semi-diameter 162.9 |
| 22 | even asphere | 158.774035 | 264.523552 | mirror | semi-diameter 123.289 |
| 23 | sphere | 534.325629 | 42.990891 | 1.5607857 | fused silica, semi-diameter 83.598 |
| 24 | sphere | -461.508523 | 1 | air | semi-diameter 82.714 |
| 25 | even asphere | -5934.605843 | 12.000066 | 1.5607857 | fused silica, semi-diameter 80.886 |
| 26 | sphere | 119.705874 | 28.744512 | air | semi-diameter 76.197 |
| 27 | even asphere | 1519.32587 | 12.058263 | 1.5607857 | fused silica, semi-diameter 77.6 |
| 28 | sphere | 141.843628 | 31.894192 | air | semi-diameter 79.343 |
| 29 | sphere | -915.926476 | 20.162536 | 1.5607857 | fused silica, semi-diameter 82.206 |
| 30 | even asphere | -205.883678 | 1.152206 | air | semi-diameter 86.328 |
| 31 | even asphere | 10322.23403 | 66.866508 | 1.5607857 | fused silica, semi-diameter 93.09 |
| 32 | sphere | -181.874156 | 1 | air | semi-diameter 109.763 |
| 33 | sphere | -421.7412 | 53.839358 | 1.5607857 | fused silica, semi-diameter 117.145 |
| 34 | sphere | -248.466964 | 0.999941 | air | semi-diameter 128.448 |
| 35 | sphere | -1926.967116 | 32.001083 | 1.5607857 | fused silica, semi-diameter 134.375 |
| 36 | sphere | -368.835919 | 1.852034 | air | semi-diameter 135.911 |
| 37 | even asphere | 354.164031 | 52.480694 | 1.5607857 | fused silica, semi-diameter 136.137 |
| 38 | sphere | -368.63102 | 1 | air | semi-diameter 135.137 |
| 39 | sphere | -828.73625 | 11.784388 | 1.5607857 | fused silica, semi-diameter 126.567 |
| 40 | even asphere | -810.714199 | 2.572951 | air | semi-diameter 124.051 |
| 41 | sphere | infinity | -1.572951 | air | stop, semi-diameter 118.262 |
| 42 | sphere | 154.167114 | 46.690534 | 1.5607857 | fused silica, semi-diameter 107.326 |
| 43 | even asphere | 9845.921815 | 1 | air | semi-diameter 104.915 |
| 44 | sphere | 90.785618 | 33.664668 | 1.5607857 | fused silica, semi-diameter 74.672 |
| 45 | sphere | 224.183877 | 1 | air | semi-diameter 69.281 |
| 46 | sphere | 52.291327 | 34.416469 | 1.5607857 | fused silica, semi-diameter 43.665 |
| 47 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 24.683 |
| 48 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 8.02E-09 | 4.2E-12 | -3.8E-16 | 1.06E-20 | 9.9E-25 | -1.56E-28 | 1.9E-32 | -9.78E-37 |
| 12 | 0 | 2.78E-07 | 3.61E-11 | -3.72E-15 | -7.33E-19 | 5.93E-22 | -1.48E-25 | 2.05E-29 | -1.01E-33 |
| 13 | 0 | -1.35E-07 | 7.65E-12 | -3.6E-15 | -1.74E-18 | 5.77E-22 | 4.63E-26 | -1.32E-29 | -4.75E-35 |
| 19 | 0 | 3.82E-08 | 4.03E-15 | -2.87E-16 | -4.72E-20 | 4.58E-23 | -1.86E-26 | 3.54E-30 | -2.52E-34 |
| 21 | -0.448249 | 0 | -6.31E-16 | 3.14E-19 | -2.63E-23 | 1.7E-27 | -6.12E-32 | 1.22E-36 | -1E-41 |
| 22 | -0.301702 | 0 | -1.93E-15 | -1.03E-18 | 1.15E-22 | -7.31E-27 | 1.26E-31 | 8.96E-36 | -2.9E-40 |
| 25 | 0 | 1.7E-07 | -1.4E-11 | 1.35E-15 | -2.19E-19 | 1.48E-23 | -6.97E-28 | -7.36E-32 | 1.12E-35 |
| 27 | 0 | -1.21E-07 | 1.82E-11 | 6.67E-16 | 8.15E-20 | 3.45E-24 | 3.08E-27 | -5.45E-31 | 1.66E-35 |
| 30 | 0 | 4.69E-08 | 4.01E-12 | -2.83E-17 | -6.69E-22 | 4.14E-24 | -1.25E-27 | 1.44E-31 | -6.05E-36 |
| 31 | 0 | -4.37E-08 | -6.8E-13 | -2.42E-16 | 3.15E-20 | -5.56E-24 | 3.74E-28 | -9.55E-33 | -7.2E-37 |
| 37 | 0 | -5.26E-08 | 1.78E-13 | 6.38E-17 | 3.79E-21 | -1.89E-25 | -3.4E-31 | 1.88E-35 | 1.27E-39 |
| 40 | 0 | -3.16E-08 | 1.4E-12 | -1.09E-17 | 6.35E-21 | -5.33E-25 | 2.59E-29 | -6.08E-34 | 8.73E-40 |
| 43 | 0 | 7.85E-10 | 6.39E-13 | -1.45E-17 | 3.1E-21 | 3.2E-25 | -5.68E-29 | 3E-33 | -3.92E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 16 in text.md |
| h | height of the image | chief ray from the object height 65, printed as semi-diameter of the image | 16.256 | mm | 0.02 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.05 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.
