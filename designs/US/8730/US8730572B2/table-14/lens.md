# Projection objective for lithography at 193 nm, 21 lenses and 2 mirrors, NA 1.3 in water

- lens: US8730572B2/table-14
- source: US8730572B2
- example: Table 14 in text.md
- type: lithography, lenses and mirrors
- elements: 23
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
patent "Catadioptric projection objective" (figure 14). A first group of lenses makes an
intermediate image, two concave mirrors that face each other image it once more, and a last group of
lenses images it onto the wafer. All parts share one straight axis. 21 lenses of fused silica and 2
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
- Stop: surface 39.
- Numerical aperture at the object 0.325.
- Field: object heights up to 65.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 264.155216 | 53.039363 | 1.5607857 | fused silica, semi-diameter 81.542 |
| 2 | even asphere | -708.29109 | 15.80469 | air | semi-diameter 84.656 |
| 3 | sphere | 198.655375 | 49.267177 | 1.5607857 | fused silica, semi-diameter 90.333 |
| 4 | sphere | -296.847851 | 1.032629 | air | semi-diameter 89.02 |
| 5 | sphere | 188395.3333 | 12.000019 | 1.5607857 | fused silica, semi-diameter 83.702 |
| 6 | sphere | 102.545536 | 14.972935 | air | semi-diameter 73.983 |
| 7 | sphere | 142.785896 | 38.44762 | 1.5607857 | fused silica, semi-diameter 75.139 |
| 8 | sphere | 7336.068136 | 1 | air | semi-diameter 73.713 |
| 9 | sphere | 106.928203 | 12.000081 | 1.5607857 | fused silica, semi-diameter 70.401 |
| 10 | sphere | 85.093164 | 1.641753 | air | semi-diameter 64.758 |
| 11 | sphere | 76.898689 | 64.469228 | 1.5607857 | fused silica, semi-diameter 64.84 |
| 12 | even asphere | -453690.3967 | 0.494708 | air | semi-diameter 50.446 |
| 13 | even asphere | 151.681366 | 18.484685 | 1.5607857 | fused silica, semi-diameter 47.423 |
| 14 | sphere | -363.490767 | 1.138548 | air | semi-diameter 43.25 |
| 15 | sphere | -423.037048 | 10 | 1.5607857 | fused silica, semi-diameter 43.525 |
| 16 | sphere | 513.67606 | 37.991004 | air | semi-diameter 45.761 |
| 17 | sphere | -54.826872 | 16.135714 | 1.5607857 | fused silica, semi-diameter 48.065 |
| 18 | sphere | -76.475326 | 2.91112 | air | semi-diameter 59.373 |
| 19 | even asphere | -235.467293 | 87.250476 | 1.5607857 | fused silica, semi-diameter 69.466 |
| 20 | sphere | -123.833603 | 270.153968 | air | semi-diameter 91.586 |
| 21 | even asphere | -189.904942 | -230.153968 | mirror | semi-diameter 154.818 |
| 22 | even asphere | 175.052549 | 279.034717 | mirror | semi-diameter 138.889 |
| 23 | sphere | 584.131276 | 18.62041 | 1.5607857 | fused silica, semi-diameter 71.907 |
| 24 | even asphere | 111.389792 | 27.300612 | air | semi-diameter 68.759 |
| 25 | even asphere | -1516.326452 | 12.000002 | 1.5607857 | fused silica, semi-diameter 69.364 |
| 26 | sphere | 147.378607 | 31.451574 | air | semi-diameter 73.254 |
| 27 | sphere | -362.020208 | 12 | 1.5607857 | fused silica, semi-diameter 76.176 |
| 28 | even asphere | -208.499815 | 1.640751 | air | semi-diameter 80.458 |
| 29 | even asphere | 2551.550571 | 58.800655 | 1.5607857 | fused silica, semi-diameter 89.721 |
| 30 | sphere | -162.566587 | 1 | air | semi-diameter 102.174 |
| 31 | sphere | -596.110808 | 30.823878 | 1.5607857 | fused silica, semi-diameter 111.779 |
| 32 | sphere | -242.915533 | 1.000004 | air | semi-diameter 115.425 |
| 33 | sphere | -1403.743088 | 66.546477 | 1.5607857 | fused silica, semi-diameter 119.764 |
| 34 | sphere | -315.509469 | 1.000866 | air | semi-diameter 126.177 |
| 35 | even asphere | 408.007384 | 50.326509 | 1.5607857 | fused silica, semi-diameter 125.404 |
| 36 | sphere | -350.602433 | 1 | air | semi-diameter 123.958 |
| 37 | sphere | -1141.174919 | 18.698745 | 1.5607857 | fused silica, semi-diameter 116.585 |
| 38 | even asphere | -446.728577 | -3.536343 | air | semi-diameter 114.214 |
| 39 | sphere | infinity | 4.536343 | air | stop, semi-diameter 109.775 |
| 40 | sphere | 159.383791 | 42.840202 | 1.5607857 | fused silica, semi-diameter 100.406 |
| 41 | even asphere | 3177.374501 | 1 | air | semi-diameter 97.192 |
| 42 | sphere | 78.804469 | 35.408881 | 1.5607857 | fused silica, semi-diameter 68.008 |
| 43 | sphere | 170.008236 | 1 | air | semi-diameter 60.471 |
| 44 | sphere | 55.898462 | 33.213214 | 1.5607857 | fused silica, semi-diameter 42.887 |
| 45 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 22.783 |
| 46 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.78E-08 | 2.66E-12 | -1.97E-16 | 2.37E-20 | -2.23E-24 | 1.48E-28 | -9.02E-34 | -2.19E-37 |
| 12 | 0 | 3.57E-07 | 1.96E-11 | 6.31E-15 | -9.55E-19 | -2.55E-22 | -8.65E-26 | 2.04E-29 | -1.29E-32 |
| 13 | 0 | -5.44E-08 | -2.4E-11 | 8.87E-15 | -7.06E-18 | 1.67E-21 | -2.22E-25 | -1.24E-28 | 8.07E-33 |
| 19 | 0 | 3.83E-08 | 2.56E-13 | -2.12E-16 | 5.73E-21 | -1E-24 | 2.39E-28 | 1.26E-32 | -1.88E-36 |
| 21 | -0.447479 | 0 | -5.59E-16 | 3.43E-19 | -3.56E-23 | 2.72E-27 | -1.16E-31 | 2.72E-36 | -2.6E-41 |
| 22 | -0.269196 | 0 | -2.35E-15 | 4.59E-21 | -1.95E-23 | 2.32E-27 | -1.42E-31 | 4.52E-36 | -5.19E-41 |
| 24 | 0 | -1.9E-07 | -9.95E-12 | -5.46E-16 | 1.36E-20 | 1.11E-23 | -1.76E-27 | 1.2E-30 | -6.74E-35 |
| 25 | 0 | -1.07E-07 | 1.9E-12 | -1.31E-16 | -8.66E-20 | 6.8E-23 | -1.45E-26 | 3.34E-30 | -2.43E-34 |
| 28 | 0 | 7.94E-08 | 3.38E-12 | 5.77E-17 | -3.25E-20 | -2.17E-25 | 4.68E-30 | 4.57E-32 | 1.76E-36 |
| 29 | 0 | -4.11E-08 | -9.39E-13 | -3.94E-17 | 7.4E-21 | -7.5E-24 | 1.58E-27 | -1.55E-31 | 6.35E-36 |
| 35 | 0 | -5.52E-08 | 2.65E-13 | 8.42E-17 | 3.45E-21 | -2.31E-25 | 2.28E-31 | 2.16E-35 | 2.04E-39 |
| 38 | 0 | -1.11E-08 | 8.65E-13 | 3.74E-17 | 3.35E-21 | -4.18E-25 | 2.67E-29 | -8.47E-34 | 5.77E-39 |
| 41 | 0 | -2.87E-08 | 2.22E-12 | -1.63E-16 | 2.19E-20 | -1.18E-24 | -2.24E-29 | 5.71E-33 | -1.82E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 14 in text.md |
| h | height of the image | chief ray from the object height 65, printed as semi-diameter of the image | 16.253 | mm | 0.02 | printed | Table 14 in text.md |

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
