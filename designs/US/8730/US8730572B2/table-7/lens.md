# Projection objective for lithography at 193 nm, 21 lenses and 2 mirrors, NA 1.2 in water

- lens: US8730572B2/table-7
- source: US8730572B2
- example: Table 7 in text.md
- type: lithography, lenses and mirrors
- elements: 23
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
- wavelength_um: 0.193
- reading: AI

## Description

Lens for printing the finest structures of chips. It images a mask onto a wafer, four times smaller,
with light of 193 nm and water between the last lens and the wafer. By Carl Zeiss SMT GmbH, from the
patent "Catadioptric projection objective" (figure 7). A first group of lenses makes an intermediate
image, two concave mirrors that face each other image it once more, and a last group of lenses
images it onto the wafer. All parts share one straight axis. 21 lenses of fused silica and 2
mirrors, 9 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are for 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 35.099987 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.3.
- Field: object heights up to 66.
- Index in front of surface 1: 1.00030168.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 127.537708 | 53.812686 | 1.5607857 | fused silica, semi-diameter 88.311 |
| 2 | sphere | -1424.403792 | 3.183483 | air | semi-diameter 85.654 |
| 3 | sphere | -759.069196 | 12 | 1.5607857 | fused silica, semi-diameter 85.361 |
| 4 | even asphere | 433.221851 | 0.999992 | 1.0002997 | nitrogen, semi-diameter 81.029 |
| 5 | sphere | 138.239142 | 29.708609 | 1.5607857 | fused silica, semi-diameter 81.573 |
| 6 | sphere | 417.683183 | 28.068546 | 1.0002997 | nitrogen, semi-diameter 79.153 |
| 7 | sphere | 178.55362 | 36.417688 | 1.5607857 | fused silica, semi-diameter 70.512 |
| 8 | sphere | -494.07005 | 2.060781 | 1.0002997 | nitrogen, semi-diameter 65.044 |
| 9 | sphere | 155.188372 | 24.032084 | 1.5607857 | fused silica, semi-diameter 54.381 |
| 10 | even asphere | 599.310224 | 35.766015 | 1.0002997 | nitrogen, semi-diameter 44.737 |
| 11 | sphere | -222.232519 | 15.518078 | 1.5607857 | fused silica, semi-diameter 43.157 |
| 12 | sphere | -158.540648 | 83.688942 | 1.0002997 | nitrogen, semi-diameter 48.398 |
| 13 | sphere | -340.58772 | 31.059836 | 1.5607857 | fused silica, semi-diameter 87.94 |
| 14 | sphere | -151.34275 | 0.999997 | 1.0002997 | nitrogen, semi-diameter 92.472 |
| 15 | sphere | -3390.668582 | 33.959537 | 1.5607857 | fused silica, semi-diameter 99.743 |
| 16 | sphere | -231.522766 | 249.6227 | 1.0002997 | nitrogen, semi-diameter 101.635 |
| 17 | even asphere | -184.547095 | -209.6227 | mirror | semi-diameter 139.73 |
| 18 | even asphere | 167.029818 | 249.92793 | mirror | semi-diameter 120.262 |
| 19 | sphere | 621.261771 | 25.224239 | 1.5607857 | fused silica, semi-diameter 88.34 |
| 20 | sphere | -556.892379 | 11.423072 | 1.0002997 | nitrogen, semi-diameter 87.849 |
| 21 | sphere | 928.352541 | 31.861443 | 1.5607857 | fused silica, semi-diameter 84.353 |
| 22 | even asphere | -3894.042096 | 4.258076 | 1.0002997 | nitrogen, semi-diameter 81.388 |
| 23 | sphere | -515.240387 | 10.001518 | 1.5607857 | fused silica, semi-diameter 80.081 |
| 24 | sphere | 128.35306 | 19.188164 | 1.0002997 | nitrogen, semi-diameter 74.104 |
| 25 | sphere | 308.870114 | 10.000043 | 1.5607857 | fused silica, semi-diameter 74.899 |
| 26 | sphere | 137.165863 | 21.160324 | 1.0002997 | nitrogen, semi-diameter 75.171 |
| 27 | sphere | 535.690303 | 10.000083 | 1.5607857 | fused silica, semi-diameter 77.414 |
| 28 | sphere | 270.832047 | 16.021774 | 1.0002997 | nitrogen, semi-diameter 81.505 |
| 29 | sphere | 6886.310806 | 36.167214 | 1.5607857 | fused silica, semi-diameter 84.419 |
| 30 | even asphere | -205.759199 | 3.943304 | 1.0002997 | nitrogen, semi-diameter 92.09 |
| 31 | even asphere | -673.879021 | 20.931667 | 1.5607857 | fused silica, semi-diameter 96.507 |
| 32 | sphere | -289.392079 | 17.53001 | 1.0002997 | nitrogen, semi-diameter 102.53 |
| 33 | sphere | -578.552137 | 45.351534 | 1.5607857 | fused silica, semi-diameter 114.339 |
| 34 | sphere | -180.862466 | 0.999999 | 1.0002997 | nitrogen, semi-diameter 118.861 |
| 35 | sphere | 486.683329 | 67.153511 | 1.5607857 | fused silica, semi-diameter 127.052 |
| 36 | sphere | -560.582675 | -0.510173 | 1.0002997 | nitrogen, semi-diameter 126.509 |
| 37 | sphere | infinity | 8.553303 | 1.0002997 | nitrogen, stop, semi-diameter 124.301 |
| 38 | even asphere | 804.757635 | 41.461871 | 1.5607857 | fused silica, semi-diameter 124.183 |
| 39 | sphere | -290.647705 | 1.000095 | 1.0002997 | nitrogen, semi-diameter 124.308 |
| 40 | sphere | 251.571322 | 46.634322 | 1.5607857 | fused silica, semi-diameter 109.472 |
| 41 | even asphere | -989.86448 | 1.000042 | 1.0002997 | nitrogen, semi-diameter 103.95 |
| 42 | sphere | 86.546078 | 40.283002 | 1.5607857 | fused silica, semi-diameter 72.678 |
| 43 | sphere | 219.985874 | 0.999974 | 1.0002997 | nitrogen, semi-diameter 63.421 |
| 44 | sphere | 87.427095 | 40.057397 | 1.5607857 | fused silica, semi-diameter 50.39 |
| 45 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 21.125 |
| 46 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 6.03E-08 | 7.6E-12 | -2.87E-17 | -1.68E-21 | 1.4E-24 | 2.15E-30 | -1.03E-32 | 1.22E-36 |
| 10 | 0 | 4.24E-07 | -3.19E-11 | 1.88E-14 | -2.25E-18 | 1.47E-21 | 4.27E-25 | -5.55E-28 | 1.42E-31 |
| 17 | -0.746204 | 0 | 3.46E-14 | -2.87E-19 | 1.04E-22 | -7.95E-27 | 3.94E-31 | -1.07E-35 | 1.22E-40 |
| 18 | -0.286924 | 0 | 6.73E-15 | -1.19E-18 | 2.14E-22 | -2.28E-26 | 1.46E-30 | -5.11E-35 | 7.66E-40 |
| 22 | 0 | -1.62E-07 | 5.78E-12 | 2.8E-16 | 2.7E-22 | -1.87E-24 | 1.45E-28 | -5.39E-33 | 1.42E-36 |
| 30 | 0 | 5.31E-08 | 1.81E-12 | 1.2E-16 | -4.21E-21 | -3.09E-25 | -6.36E-31 | -1.97E-33 | -7.59E-38 |
| 31 | 0 | -5.32E-08 | -1.14E-13 | 8.83E-17 | -8.32E-21 | 3.44E-25 | -3.35E-29 | 1.94E-33 | -2.07E-37 |
| 38 | 0 | -3.9E-08 | 4.45E-15 | 4.67E-17 | -1.21E-21 | 3.05E-27 | 9.87E-32 | 3.24E-38 | 7.29E-42 |
| 41 | 0 | -2.16E-08 | 2.47E-12 | -8.51E-17 | 3.85E-21 | -1.62E-25 | 5.85E-30 | -6.78E-35 | -7.43E-40 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35.1 in front of surface 1 | 3 | mm | 0.002 | printed | Table 7 in text.md |
| h | height of the image | chief ray from the object height 66, printed as semi-diameter of the image | 16.5 | mm | 0.02 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.005 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The spaces between the lenses are filled with nitrogen (index 1.0003). The space in front of
  surface 1 has the index 1.00030168 (called LUFTV193 in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
