# Projection objective for lithography at 193 nm, 13 lenses and 2 mirrors, NA 1.2 in water

- lens: US8730572B2/table-2
- source: US8730572B2
- example: Table 2 in text.md
- type: lithography, lenses and mirrors
- elements: 15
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
patent "Catadioptric projection objective" (figure 2). A first group of lenses makes an intermediate
image, two concave mirrors that face each other image it once more, and a last group of lenses
images it onto the wafer. All parts share one straight axis. 13 lenses of fused silica and 2
mirrors, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are for 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 35.375532 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.3.
- Field: object heights up to 66.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 131.949135 | 35.970704 | 1.5603831 | fused silica, semi-diameter 87.585 |
| 2 | sphere | 406.761557 | 104.80906 | air | semi-diameter 85.863 |
| 3 | sphere | 3059.843345 | 27.506721 | 1.5603831 | fused silica, semi-diameter 75.651 |
| 4 | sphere | -198.500428 | 1.017885 | air | semi-diameter 74.735 |
| 5 | sphere | 130.040913 | 27.00543 | 1.5607857 | fused silica, semi-diameter 63.806 |
| 6 | sphere | 645.092151 | 131.039998 | air | semi-diameter 59.727 |
| 7 | sphere | 295.611694 | 27.141936 | 1.5607857 | fused silica, semi-diameter 73.901 |
| 8 | sphere | -488.184201 | 269.934616 | air | semi-diameter 75.186 |
| 9 | even asphere | -168.378905 | -229.757172 | mirror | semi-diameter 146.55 |
| 10 | even asphere | 191.880744 | 321.03168 | mirror | semi-diameter 142.027 |
| 11 | sphere | 3866.479073 | 15 | 1.5603831 | fused silica, semi-diameter 84.264 |
| 12 | sphere | 200.296391 | 23.187613 | air | semi-diameter 81.401 |
| 13 | sphere | -853.282183 | 12 | 1.5603831 | fused silica, semi-diameter 81.615 |
| 14 | sphere | 183.221555 | 40.757592 | air | semi-diameter 85.452 |
| 15 | sphere | -260.121033 | 40.375633 | 1.5603831 | fused silica, semi-diameter 88.116 |
| 16 | sphere | -119.830244 | 1.000373 | air | semi-diameter 93.697 |
| 17 | sphere | 377.105699 | 25.88629 | 1.5603831 | fused silica, semi-diameter 107.44 |
| 18 | even asphere | 806.870168 | 6.60952 | air | semi-diameter 108.283 |
| 19 | sphere | 402.481304 | 53.968509 | 1.5603831 | fused silica, semi-diameter 109.043 |
| 20 | sphere | -239.942098 | 30.458674 | air | semi-diameter 110.617 |
| 21 | sphere | infinity | 0 | air | stop, semi-diameter 105.938 |
| 22 | sphere | 448.147113 | 83.062268 | 1.5603831 | fused silica, semi-diameter 104.924 |
| 23 | sphere | -279.740357 | 1 | air | semi-diameter 97.993 |
| 24 | sphere | 225.5812 | 54.802627 | 1.5603831 | fused silica, semi-diameter 86.607 |
| 25 | sphere | -998.977091 | 1 | air | semi-diameter 76.79 |
| 26 | sphere | 66.501558 | 33.495315 | 1.5603831 | fused silica, semi-diameter 57.153 |
| 27 | sphere | 131.610919 | 0.100001 | air | semi-diameter 48.532 |
| 28 | sphere | 49.614771 | 31.476238 | 1.5603831 | fused silica, semi-diameter 37.98 |
| 29 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 21.144 |
| 30 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | -0.452326 | 0 | 7.69E-14 | -1.99E-18 | 4.9E-22 | -2.26E-26 | 5.71E-31 |
| 10 | -0.261902 | 0 | -1.44E-15 | 2.07E-19 | -1.14E-23 | -5.61E-28 | 4E-32 |
| 18 | 0 | 9.85E-08 | 6.78E-13 | -8.47E-17 | -2.33E-21 | -3.9E-27 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35.3755 in front of surface 1 | 3 | mm | 0.002 | printed | Table 2 in text.md |
| h | height of the image | chief ray from the object height 66, printed as semi-diameter of the image | 16.918 | mm | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- A few edge rays miss the image point by up to 0.1 to 0.3 mm. The design has only three aspheric
  surfaces, and their coefficients are printed with three digits.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.
