# Projection objective for lithography at 193 nm, 21 lenses and 2 mirrors, NA 1.2 in water

- lens: US8730572B2/table-10
- source: US8730572B2
- example: Table 10 in text.md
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
patent "Catadioptric projection objective" (figure 10). A first group of lenses makes an
intermediate image, two concave mirrors that face each other image it once more, and a last group of
lenses images it onto the wafer. All parts share one straight axis. 21 lenses of fused silica and 2
mirrors, 7 aspheric surfaces.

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
- Stop: surface 39.
- Numerical aperture at the object 0.3.
- Field: object heights up to 66.
- Index in front of surface 1: 1.00030168.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 287.201368 | 23.165416 | 1.5607857 | fused silica, semi-diameter 80.746 |
| 2 | sphere | 9548.563984 | 5.351787 | 1.0002997 | nitrogen, semi-diameter 81.708 |
| 3 | sphere | 237.938727 | 27.034898 | 1.5607857 | fused silica, semi-diameter 84.398 |
| 4 | sphere | 9748.474128 | 5.009226 | 1.0002997 | nitrogen, semi-diameter 83.75 |
| 5 | sphere | 162.029839 | 30.440188 | 1.5607857 | fused silica, semi-diameter 81.611 |
| 6 | sphere | 97.700439 | 24.108143 | 1.0002997 | nitrogen, semi-diameter 71.632 |
| 7 | sphere | 285.67649 | 59.994975 | 1.5607857 | fused silica, semi-diameter 72.04 |
| 8 | sphere | -212.500863 | 1.413267 | 1.0002997 | nitrogen, semi-diameter 73.053 |
| 9 | sphere | 231.286954 | 59.984338 | 1.5607857 | fused silica, semi-diameter 68.81 |
| 10 | sphere | -272.808567 | 19.053716 | 1.0002997 | nitrogen, semi-diameter 59.332 |
| 11 | sphere | 470.335844 | 27.320605 | 1.5607857 | fused silica, semi-diameter 44.739 |
| 12 | sphere | -139.04097 | 1.780746 | 1.0002997 | nitrogen, semi-diameter 45.687 |
| 13 | sphere | -127.442683 | 14.466354 | 1.5607857 | fused silica, semi-diameter 45.809 |
| 14 | sphere | -301.722518 | 29.641205 | 1.0002997 | nitrogen, semi-diameter 49.864 |
| 15 | sphere | -87.764582 | 15.000004 | 1.5607857 | fused silica, semi-diameter 53.623 |
| 16 | sphere | -141.229355 | 34.507463 | 1.0002997 | nitrogen, semi-diameter 61.571 |
| 17 | sphere | -259.685309 | 20.689312 | 1.5607857 | fused silica, semi-diameter 75.669 |
| 18 | sphere | -163.685953 | 1.001108 | 1.0002997 | nitrogen, semi-diameter 79.628 |
| 19 | sphere | -425.644839 | 25.473178 | 1.5607857 | fused silica, semi-diameter 82.933 |
| 20 | sphere | -177.604049 | 271.436522 | 1.0002997 | nitrogen, semi-diameter 85.588 |
| 21 | even asphere | -192.411117 | -231.436522 | mirror | semi-diameter 145.837 |
| 22 | even asphere | 181.316474 | 275.635733 | mirror | semi-diameter 127.943 |
| 23 | sphere | 160.280773 | 39.766183 | 1.5607857 | fused silica, semi-diameter 84.727 |
| 24 | sphere | 433.630809 | 1.168124 | 1.0002997 | nitrogen, semi-diameter 79.442 |
| 25 | sphere | 172.894805 | 12.000005 | 1.5607857 | fused silica, semi-diameter 76.455 |
| 26 | even asphere | 142.708343 | 25.834202 | 1.0002997 | nitrogen, semi-diameter 72.617 |
| 27 | sphere | -522.138568 | 12 | 1.5607857 | fused silica, semi-diameter 71.538 |
| 28 | sphere | 98.617841 | 39.707255 | 1.0002997 | nitrogen, semi-diameter 66.149 |
| 29 | sphere | -242.043593 | 13.973969 | 1.5607857 | fused silica, semi-diameter 67.886 |
| 30 | even asphere | -428.430378 | 1.113943 | 1.0002997 | nitrogen, semi-diameter 76.048 |
| 31 | even asphere | 1395.872365 | 59.770439 | 1.5607857 | fused silica, semi-diameter 77.227 |
| 32 | sphere | -200.881136 | 0.999953 | 1.0002997 | nitrogen, semi-diameter 94.132 |
| 33 | sphere | -796.373326 | 36.651147 | 1.5607857 | fused silica, semi-diameter 101.811 |
| 34 | sphere | -231.145256 | 0.999958 | 1.0002997 | nitrogen, semi-diameter 107.115 |
| 35 | sphere | 1394.739591 | 34.401193 | 1.5607857 | fused silica, semi-diameter 113.699 |
| 36 | sphere | -367.962973 | 0.999965 | 1.0002997 | nitrogen, semi-diameter 114.834 |
| 37 | even asphere | 501.517244 | 61.420268 | 1.5607857 | fused silica, semi-diameter 114.165 |
| 38 | sphere | -252.939454 | -26.770128 | 1.0002997 | nitrogen, semi-diameter 113.428 |
| 39 | sphere | infinity | 27.770123 | 1.0002997 | nitrogen, stop, semi-diameter 113.395 |
| 40 | sphere | 219.357199 | 45.58316 | 1.5607857 | fused silica, semi-diameter 104.413 |
| 41 | even asphere | -692.879408 | 0.999976 | 1.0002997 | nitrogen, semi-diameter 100.937 |
| 42 | sphere | 89.810973 | 40.252244 | 1.5607857 | fused silica, semi-diameter 73.593 |
| 43 | sphere | 252.083859 | 1.000011 | 1.0002997 | nitrogen, semi-diameter 64.98 |
| 44 | sphere | 72.146642 | 41.286323 | 1.5607857 | fused silica, semi-diameter 48.589 |
| 45 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 21.154 |
| 46 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 21 | -0.459313 | 0 | 1.02E-14 | -5.02E-19 | 7.89E-23 | -5.82E-27 | 2.63E-31 | -6.44E-36 | 6.64E-41 |
| 22 | -0.341948 | 0 | -4.95E-15 | 2.15E-19 | -9.13E-23 | 1.06E-26 | -7.2E-31 | 2.52E-35 | -3.58E-40 |
| 26 | 0 | -8.7E-08 | -1.61E-12 | 1.9E-16 | -5.76E-20 | 1.91E-23 | -5.62E-27 | 7.41E-31 | -4.73E-35 |
| 30 | 0 | 1.71E-07 | 6.01E-12 | 5.8E-17 | -5.21E-20 | -8.66E-24 | -1.36E-27 | 6.08E-31 | -5.19E-35 |
| 31 | 0 | -5.72E-08 | -2.3E-13 | 1.96E-16 | -1.01E-20 | -1.44E-23 | 2.35E-27 | -1.26E-31 | -3.01E-36 |
| 37 | 0 | -5.65E-08 | 8.17E-14 | 8.43E-17 | -7.58E-22 | -6.19E-26 | -8.89E-31 | 1E-34 | -1.44E-39 |
| 41 | 0 | -2.58E-08 | 3.95E-12 | -2.5E-16 | 2.34E-20 | -2.23E-24 | 1.68E-28 | -7.72E-33 | 1.6E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 10 in text.md |
| h | height of the image | chief ray from the object height 66, printed as semi-diameter of the image | 16.501 | mm | 0.02 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.06 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The spaces between the lenses are filled with nitrogen (index 1.0003). The space in front of
  surface 1 has the index 1.00030168 (called LUFTV193 in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
