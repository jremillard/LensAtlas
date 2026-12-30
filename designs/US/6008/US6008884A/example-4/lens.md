# US6008884A, example 4: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-4
- source: US6008884A
- example: Working example 4, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 29 lenses are of fused silica
and 5 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -468.68095 | 18 | 1.50839 |  |
| 2 | 252.77895 | 3.23364 | air |  |
| 3 | 298.24991 | 25.839827 | 1.50839 | asphere |
| 4 | -360.06032 | 0.5 | air |  |
| 5 | 417.93565 | 22.562122 | 1.50839 |  |
| 6 | -441.51797 | 0.5 | air |  |
| 7 | 263.82049 | 22.126107 | 1.50839 |  |
| 8 | -1375.42189 | 0.5 | air |  |
| 9 | 198.61141 | 29.172376 | 1.50839 |  |
| 10 | 125.13733 | 17.59336 | air |  |
| 11 | 416.27288 | 13 | 1.50839 |  |
| 12 | 154.18091 | 19.2381 | air |  |
| 13 | -668.9202 | 13 | 1.50839 |  |
| 14 | 199.41335 | 21.813538 | air |  |
| 15 | -256.36164 | 13 | 1.50839 |  |
| 16 | 444.9615 | 31.095384 | air | asphere |
| 17 | -130.5922 | 13 | 1.50839 |  |
| 18 | -921.24542 | 12.38014 | air |  |
| 19 | -411.14738 | 25.38458 | 1.50839 |  |
| 20 | -189.32775 | 1.174238 | air |  |
| 21 | -1445.99115 | 33.93471 | 1.50839 |  |
| 22 | -253.88856 | 0.5 | air |  |
| 23 | -17379.37023 | 39.125426 | 1.50839 |  |
| 24 | -300 | 0.5 | air |  |
| 25 | 596.09906 | 39.230416 | 1.50839 |  |
| 26 | -610.8505 | 0.5 | air |  |
| 27 | 355.24038 | 38.55169 | 1.50839 |  |
| 28 | -2079.35584 | 2.303654 | air |  |
| 29 | 207.42218 | 35.035451 | 1.50839 |  |
| 30 | 673.51306 | 18.3141 | air | asphere |
| 31 | 1277.16954 | 14.138411 | 1.50839 |  |
| 32 | 150.32702 | 32.93073 | air |  |
| 33 | -2376.89219 | 13.177083 | 1.50839 |  |
| 34 | 156.56831 | 46.042396 | air | asphere |
| 35 | -155.65637 | 13.177083 | 1.50839 |  |
| 36 | -845.75387 | 27.494867 | air |  |
| 37 | -151.25828 | 20.850589 | 1.50839 |  |
| 38 | -4346.25296 | 16.782509 | air |  |
| 39 | -616.9934 | 25.875 | 1.50839 | asphere |
| 40 | -202.18912 | 2.221807 | air |  |
| 41 | infinity | 12.65 | air | stop |
| 42 | 4310.61591 | 41.857209 | 1.50839 |  |
| 43 | -298.03165 | 0.760827 | air |  |
| 44 | 448.01359 | 49.37387 | 1.50839 |  |
| 45 | -450.13834 | 18.123926 | air |  |
| 46 | -280.66611 | 21.961806 | 1.50839 |  |
| 47 | -400 | 3.771463 | air |  |
| 48 | 388.15249 | 35.013919 | 1.50839 |  |
| 49 | 2500 | 4.945986 | air |  |
| 50 | 274.68742 | 35.755123 | 1.50839 |  |
| 51 | 1268.22336 | 0.5 | air |  |
| 52 | 161 | 35.804931 | 1.50839 |  |
| 53 | 325.39957 | 0.5 | air |  |
| 54 | 144.80153 | 30.033841 | 1.50839 |  |
| 55 | 293.86133 | 9.204704 | air |  |
| 56 | 550 | 13 | 1.50839 |  |
| 57 | 89.5223 | 26.819022 | air |  |
| 58 | 87.53044 | 61.711363 | 1.50839 |  |
| 59 | 495.57398 | 14.412672 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.965373 | 4.69769E-09 | -1.90197E-13 | 1.12631E-17 | -3.55099E-21 | 7.09289E-25 | -9.16514E-29 | 5.86833E-33 |
| 16 | -2.033092 | -1.53014E-09 | -5.74525E-13 | -1.70686E-17 | 6.50293E-22 | 0 | 0 | 0 |
| 30 | -0.023006 | -1.04624E-11 | 1.52933E-15 | 5.81088E-19 | -5.50392E-23 | 1.24756E-27 | 0 | 0 |
| 34 | 0.135728 | -7.15391E-09 | -6.07874E-13 | -3.50272E-17 | 2.34373E-22 | 0 | 0 | 0 |
| 39 | 2.262632 | -1.1208E-09 | 6.86428E-15 | -1.4314E-18 | 1.12838E-22 | -7.14641E-28 | -2.08714E-31 | 7.05742E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 14.412672 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Length from object to image: printed 1200 mm, sum of the table 1200.000 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: the term D of surface 3 is printed as .355099E-20. With a minus sign the blur
  (rms, at the best common focus) at field 0, 0.5, 0.8 and 1 is 0.39, 0.09, 0.08 and 0.06 um; as
  printed it is 0.39, 0.26, 4.8 and 28 um.
