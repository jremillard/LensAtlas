# Projection objective for lithography at 193 nm, 22 lenses and 2 mirrors, NA 1.3 in water

- lens: US8730572B2/table-15
- source: US8730572B2
- example: Table 15 in text.md
- type: lithography, lenses and mirrors
- elements: 24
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
patent "Catadioptric projection objective" (figure 15). A first group of lenses makes an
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
- Numerical aperture at the object 0.325.
- Field: object heights up to 65.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 220.440206 | 90.193314 | 1.5607857 | fused silica, semi-diameter 82.632 |
| 2 | even asphere | -2258.387326 | 0.099978 | air | semi-diameter 86.391 |
| 3 | sphere | 191.078269 | 45.21979 | 1.5607857 | fused silica, semi-diameter 89.197 |
| 4 | sphere | -346.939277 | 5.038291 | air | semi-diameter 87.936 |
| 5 | sphere | -862.704276 | 11.999955 | 1.5607857 | fused silica, semi-diameter 83.714 |
| 6 | sphere | 106.229194 | 9.360323 | air | semi-diameter 75.459 |
| 7 | sphere | 124.368852 | 37.350319 | 1.5607857 | fused silica, semi-diameter 77.121 |
| 8 | sphere | 2278.621151 | 1 | air | semi-diameter 75.985 |
| 9 | sphere | 130.547812 | 11.999956 | 1.5607857 | fused silica, semi-diameter 73.073 |
| 10 | sphere | 97.147988 | 1.00002 | air | semi-diameter 67.707 |
| 11 | sphere | 80.762223 | 48.20009 | 1.5607857 | fused silica, semi-diameter 67.797 |
| 12 | even asphere | -836.844333 | 0.735286 | air | semi-diameter 62.235 |
| 13 | even asphere | 146.655061 | 35.349711 | 1.5607857 | fused silica, semi-diameter 56.269 |
| 14 | sphere | -325.682663 | 5.303246 | air | semi-diameter 44.684 |
| 15 | sphere | -237.715704 | 10 | 1.5607857 | fused silica, semi-diameter 42.717 |
| 16 | sphere | 97614.51754 | 31.113387 | air | semi-diameter 44.942 |
| 17 | sphere | -55.878516 | 25.725119 | 1.5607857 | fused silica, semi-diameter 46.52 |
| 18 | sphere | -84.463856 | 3.412335 | air | semi-diameter 61.171 |
| 19 | even asphere | -206.813589 | 73.554079 | 1.5607857 | fused silica, semi-diameter 68.435 |
| 20 | sphere | -122.996844 | 265.817443 | air | semi-diameter 87.048 |
| 21 | even asphere | -188.846432 | -225.817443 | mirror | semi-diameter 158.348 |
| 22 | even asphere | 170.512895 | 266.104304 | mirror | semi-diameter 131.309 |
| 23 | sphere | 617.040338 | 25.358997 | 1.5607857 | fused silica, semi-diameter 77.734 |
| 24 | sphere | -340.978557 | 1 | air | semi-diameter 76.849 |
| 25 | even asphere | -575.873317 | 11.999961 | 1.5607857 | fused silica, semi-diameter 74.709 |
| 26 | sphere | 127.056764 | 29.486792 | air | semi-diameter 68.944 |
| 27 | even asphere | -919.909026 | 11.999959 | 1.5607857 | fused silica, semi-diameter 69.382 |
| 28 | sphere | 141.247218 | 33.090673 | air | semi-diameter 73.039 |
| 29 | sphere | -327.789177 | 14.007072 | 1.5607857 | fused silica, semi-diameter 76.032 |
| 30 | even asphere | -187.527488 | 1.002508 | air | semi-diameter 80.888 |
| 31 | even asphere | 1268.298268 | 66.023641 | 1.5607857 | fused silica, semi-diameter 92.44 |
| 32 | sphere | -172.960759 | 1 | air | semi-diameter 106.476 |
| 33 | sphere | -551.894279 | 31.122194 | 1.5607857 | fused silica, semi-diameter 114.794 |
| 34 | sphere | -248.493705 | 2.656579 | air | semi-diameter 118.516 |
| 35 | sphere | -5734.547222 | 50.472484 | 1.5607857 | fused silica, semi-diameter 123.221 |
| 36 | sphere | -350.590281 | 3.163294 | air | semi-diameter 126.143 |
| 37 | even asphere | 402.358109 | 43.558538 | 1.5607857 | fused silica, semi-diameter 124.07 |
| 38 | sphere | -381.952357 | 1 | air | semi-diameter 122.788 |
| 39 | sphere | -1074.912987 | 18.425846 | 1.5607857 | fused silica, semi-diameter 116.413 |
| 40 | even asphere | -432.576165 | -8.977508 | air | semi-diameter 114.127 |
| 41 | sphere | infinity | 9.977508 | air | stop, semi-diameter 111.763 |
| 42 | sphere | 180.300844 | 40.797225 | 1.5607857 | fused silica, semi-diameter 101.129 |
| 43 | even asphere | 6426.19364 | 1 | air | semi-diameter 97.236 |
| 44 | sphere | 84.482776 | 36.262612 | 1.5607857 | fused silica, semi-diameter 70.522 |
| 45 | sphere | 215.215262 | 1 | air | semi-diameter 63.323 |
| 46 | sphere | 53.879713 | 33.812201 | 1.5607857 | fused silica, semi-diameter 42.561 |
| 47 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 22.774 |
| 48 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.23E-08 | 4.33E-12 | -3.03E-16 | 2.79E-20 | -3.36E-24 | 2.26E-28 | -2.8E-33 | -1.73E-37 |
| 12 | 0 | 1.88E-07 | 2.77E-11 | -4.05E-15 | -2.39E-18 | 1.4E-21 | -3.87E-25 | 5.49E-29 | -3.09E-33 |
| 13 | 0 | -1.64E-07 | -1.41E-12 | -5.95E-15 | -2.18E-18 | 6.2E-22 | -4.85E-26 | 2.56E-29 | -4.08E-33 |
| 19 | 0 | 1E-08 | -4.07E-13 | -1.03E-16 | 2.01E-20 | -6.52E-24 | 1.34E-27 | -1.27E-31 | 5.46E-36 |
| 21 | -0.468594 | 0 | 1.68E-16 | 2.66E-19 | -2.52E-23 | 1.91E-27 | -8.03E-32 | 1.83E-36 | -1.72E-41 |
| 22 | -0.258782 | 0 | -2.25E-15 | 4.56E-19 | -7.45E-23 | 7.82E-27 | -4.5E-31 | 1.44E-35 | -1.76E-40 |
| 25 | 0 | 1.46E-07 | -1.14E-11 | 1.33E-15 | -1.5E-19 | 7.5E-24 | 1.43E-28 | -1.3E-31 | 1.14E-35 |
| 27 | 0 | -1.45E-07 | 1.44E-11 | 1.58E-16 | -1.6E-19 | 6.2E-23 | -1.02E-26 | 1.65E-30 | -1.59E-34 |
| 30 | 0 | 6.78E-08 | 5.29E-12 | 2.99E-17 | -3.15E-20 | 3.57E-24 | -7.69E-28 | 6.47E-32 | -4.37E-37 |
| 31 | 0 | -4.22E-08 | -1.13E-13 | -2.12E-16 | 3.7E-20 | -8.27E-24 | 1.28E-27 | -1.13E-31 | 4.59E-36 |
| 37 | 0 | -5.99E-08 | 4.92E-13 | 8.41E-17 | 4.25E-21 | -2.88E-25 | 5.24E-31 | 5.37E-35 | 1.09E-39 |
| 40 | 0 | -1.37E-08 | 1.2E-12 | 1.32E-17 | 5.28E-21 | -5.23E-25 | 2.93E-29 | -9.06E-34 | 2.79E-39 |
| 43 | 0 | -2.1E-08 | 1.02E-12 | -2.69E-18 | 7.37E-21 | -3.9E-25 | -7.25E-30 | 1.51E-33 | -1.24E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35 in front of surface 1 | 3 | mm | 0.002 | printed | Table 15 in text.md |
| h | height of the image | chief ray from the object height 65, printed as semi-diameter of the image | 16.253 | mm | 0.02 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- Rays at the edge of the aperture miss the image point by up to 0.14 mm. This comes from the
  coefficients, which are printed with three digits: changes in the last digit bring the spot down
  to 0.01 to 0.1 um.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.
