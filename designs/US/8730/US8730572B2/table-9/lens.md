# Projection objective for lithography at 193 nm, 20 lenses and 2 mirrors, NA 1.2 in water

- lens: US8730572B2/table-9
- source: US8730572B2
- example: Table 9 in text.md
- type: lithography, lenses and mirrors
- elements: 22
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
patent "Catadioptric projection objective" (figure 9). A first group of lenses makes an intermediate
image, two concave mirrors that face each other image it once more, and a last group of lenses
images it onto the wafer. All parts share one straight axis. 20 lenses of fused silica and 2
mirrors, 8 aspheric surfaces.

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
- Stop: surface 37.
- Numerical aperture at the object 0.3.
- Field: object heights up to 66.
- Index in front of surface 1: 1.00030168.
- Image: surface 44, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 167.582589 | 42.122596 | 1.5607857 | fused silica, semi-diameter 84.14 |
| 2 | sphere | -417.631156 | 7.351797 | air | semi-diameter 83.778 |
| 3 | sphere | -242.658436 | 14.999993 | 1.5607857 | fused silica, semi-diameter 83.61 |
| 4 | sphere | -639.381532 | 1 | 1.0002997 | nitrogen, semi-diameter 84.261 |
| 5 | sphere | 118.161915 | 52.272937 | 1.5607857 | fused silica, semi-diameter 82.935 |
| 6 | sphere | -405.15896 | 2.506345 | 1.0002997 | nitrogen, semi-diameter 79.384 |
| 7 | sphere | -349.632507 | 57.987649 | 1.5607857 | fused silica, semi-diameter 78.093 |
| 8 | sphere | -625.61536 | 0.999978 | 1.0002997 | nitrogen, semi-diameter 57.316 |
| 9 | sphere | 258.6518 | 13.775087 | 1.5607857 | fused silica, semi-diameter 51.65 |
| 10 | even asphere | 3309.642007 | 6.085525 | 1.0002997 | nitrogen, semi-diameter 46.297 |
| 11 | sphere | 2505.032734 | 45.485164 | 1.5607857 | fused silica, semi-diameter 44.366 |
| 12 | sphere | -160.280782 | 83.214895 | 1.0002997 | nitrogen, semi-diameter 43.224 |
| 13 | sphere | -179.709766 | 28.095749 | 1.5607857 | fused silica, semi-diameter 75.748 |
| 14 | sphere | -113.094268 | 0.99999 | 1.0002997 | nitrogen, semi-diameter 80.728 |
| 15 | sphere | -828.761389 | 28.910199 | 1.5607857 | fused silica, semi-diameter 86.836 |
| 16 | sphere | -193.020806 | 237.594315 | 1.0002997 | nitrogen, semi-diameter 88.806 |
| 17 | even asphere | -170.301754 | -197.594315 | mirror | semi-diameter 137.191 |
| 18 | even asphere | 164.75935 | 237.900412 | mirror | semi-diameter 114.069 |
| 19 | sphere | 213.979631 | 41.964013 | 1.5607857 | fused silica, semi-diameter 95.394 |
| 20 | sphere | -571.726494 | 30.907497 | 1.0002997 | nitrogen, semi-diameter 93.468 |
| 21 | sphere | -607.905756 | 12.000001 | 1.5607857 | fused silica, semi-diameter 81.046 |
| 22 | even asphere | 213.467641 | 20.540794 | 1.0002997 | nitrogen, semi-diameter 75.725 |
| 23 | sphere | 118232.9153 | 10.073155 | 1.5607857 | fused silica, semi-diameter 75.17 |
| 24 | sphere | 134.456642 | 11.393332 | 1.0002997 | nitrogen, semi-diameter 73.687 |
| 25 | sphere | 193.022977 | 12.19948 | 1.5607857 | fused silica, semi-diameter 75.339 |
| 26 | sphere | 149.820622 | 39.058556 | 1.0002997 | nitrogen, semi-diameter 76.132 |
| 27 | sphere | -473.179277 | 16.280318 | 1.5607857 | fused silica, semi-diameter 82.022 |
| 28 | even asphere | -265.194438 | 3.071697 | 1.0002997 | nitrogen, semi-diameter 88.666 |
| 29 | even asphere | -596.281929 | 34.549024 | 1.5607857 | fused silica, semi-diameter 89.977 |
| 30 | sphere | -234.857742 | 2.605623 | 1.0002997 | nitrogen, semi-diameter 100.123 |
| 31 | sphere | -681.432168 | 46.50367 | 1.5607857 | fused silica, semi-diameter 108.764 |
| 32 | sphere | -170.41214 | 29.245335 | 1.0002997 | nitrogen, semi-diameter 113.403 |
| 33 | sphere | 709.34663 | 59.972517 | 1.5607857 | fused silica, semi-diameter 125.713 |
| 34 | sphere | -519.598522 | 1.519132 | 1.0002997 | nitrogen, semi-diameter 126.621 |
| 35 | even asphere | 450.108474 | 47.183961 | 1.5607857 | fused silica, semi-diameter 123.987 |
| 36 | sphere | -298.350498 | -21.086597 | 1.0002997 | nitrogen, semi-diameter 122.98 |
| 37 | sphere | infinity | 23.537621 | 1.0002997 | nitrogen, stop, semi-diameter 120.368 |
| 38 | sphere | 195.285408 | 43.215118 | 1.5607857 | fused silica, semi-diameter 105.824 |
| 39 | even asphere | 22862.90022 | 1.012838 | 1.0002997 | nitrogen, semi-diameter 100.964 |
| 40 | sphere | 97.777305 | 39.731996 | 1.5607857 | fused silica, semi-diameter 76.541 |
| 41 | sphere | 292.58902 | 4.247054 | 1.0002997 | nitrogen, semi-diameter 67.621 |
| 42 | sphere | 77.06685 | 38.565556 | 1.5607857 | fused silica, semi-diameter 47.651 |
| 43 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 21.068 |
| 44 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 4.5E-07 | -2.7E-11 | 4.11E-14 | -1.48E-17 | 1.25E-20 | -3.96E-24 | 4.61E-28 | 5.89E-32 |
| 17 | -0.609408 | 0 | 7.78E-15 | 3.36E-19 | -2.72E-23 | 2.59E-27 | -1.24E-31 | 3.13E-36 | -3.19E-41 |
| 18 | -0.404331 | 0 | -9.34E-15 | -6.87E-19 | 1.64E-25 | 2.75E-27 | -6.03E-31 | 3.69E-35 | -8.59E-40 |
| 22 | 0 | -6.14E-08 | 3.42E-12 | 2.9E-16 | -4.54E-21 | -1.65E-24 | 1.25E-27 | -1.97E-31 | 1.57E-35 |
| 28 | 0 | 1.09E-07 | 3.58E-12 | 5.02E-16 | -3.35E-20 | -2.3E-24 | 5E-29 | -3.03E-32 | 2.67E-36 |
| 29 | 0 | -2.77E-08 | -7.08E-13 | 5.74E-16 | -4.78E-20 | 3.19E-24 | -2.07E-28 | 6.57E-33 | -8.15E-37 |
| 35 | 0 | -4.34E-08 | 1.12E-13 | 5.13E-17 | -1.19E-21 | -1.83E-26 | 2.98E-31 | 3.65E-35 | -9.28E-40 |
| 39 | 0 | -1.96E-08 | 2.57E-12 | -8.29E-17 | 5.74E-21 | -6.59E-25 | 5.81E-29 | -2.82E-33 | 5.86E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 9 in text.md |
| h | height of the image | chief ray from the object height 66, printed as semi-diameter of the image | 16.5 | mm | 0.02 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.08 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The spaces between the lenses are filled with nitrogen (index 1.0003). The space in front of
  surface 1 has the index 1.00030168 (called LUFTV193 in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
