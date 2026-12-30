# Projection objective for lithography at 193 nm, one concave mirror and two folding mirrors, NA 1.25 in water

- lens: US10146137B2/table-4
- source: US10146137B2
- example: Tables 4 and 5 in text.md
- type: lithography, lenses and mirrors
- elements: 32
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.25
- wavelength_um: 0.193
- reading: AI

## Description

Lens for printing the finest structures of chips. It images a mask onto a wafer, four times smaller,
with light of 193 nm and water between the last lens and the wafer. By Carl Zeiss SMT GmbH, from the
patent "Catadioptric projection objective including a reflective optical component and a measuring
device" (figure 2). A first group of lenses makes an intermediate image near a plane folding mirror.
The light then passes two lenses twice, on the way to a concave mirror and back, makes a second
intermediate image near a second folding mirror, and a last group images it onto the wafer. The
patent uses the concave mirror or a folding mirror as a place to measure the light during the
exposure.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are for 193.37 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 81.9091 from surface 1.
- Stop: surface 52.
- Numerical aperture at the object 0.3125.
- Field: object heights up to 60.033.
- Image: surface 63, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 2634.49417 | 21.2504 | 1.5603261 | fused silica, semi-diameter 84.607 |
| 2 | sphere | -395.77168 | 1 | air | semi-diameter 86.438 |
| 3 | sphere | 150 | 50 | 1.5603261 | fused silica, semi-diameter 93.055 |
| 4 | sphere | 369.68733 | 54.9152 | air | semi-diameter 87.911 |
| 5 | sphere | 179.71446 | 34.0868 | 1.5603261 | fused silica, semi-diameter 79.061 |
| 6 | even asphere | -477.803632 | 6.6932 | air | semi-diameter 75.808 |
| 7 | sphere | 88.93816 | 50 | 1.5603261 | fused silica, semi-diameter 61.395 |
| 8 | sphere | 91.86919 | 23.6059 | air | semi-diameter 41.199 |
| 9 | sphere | -98.63242 | 50 | 1.5603261 | fused silica, semi-diameter 38.263 |
| 10 | sphere | -88.50639 | 12.0495 | air | semi-diameter 54.125 |
| 11 | sphere | -76.47008 | 38.6573 | 1.5603261 | fused silica, semi-diameter 55.652 |
| 12 | sphere | -344.46033 | 15.7028 | air | semi-diameter 81.919 |
| 13 | sphere | -334.92667 | 50.0661 | 1.5603261 | fused silica, semi-diameter 90.78 |
| 14 | sphere | -117.23873 | 1 | air | semi-diameter 96.774 |
| 15 | even asphere | -395.286603 | 43.8716 | 1.5603261 | fused silica, semi-diameter 102.141 |
| 16 | sphere | -181.49712 | 1 | air | semi-diameter 106.823 |
| 17 | sphere | 289.19628 | 27.8483 | 1.5603261 | fused silica, semi-diameter 102.338 |
| 18 | sphere | 5892.12201 | 12.1517 | air | semi-diameter 100.491 |
| 19 | sphere | 227.01362 | 27.157 | 1.5603261 | fused silica, semi-diameter 91.787 |
| 20 | even asphere | 3443.763345 | 69 | air | semi-diameter 88.482 |
| 21 | sphere | infinity | -236.5116 | mirror | plane folding mirror, 45 degrees in the real lens, semi-diameter 93.01 |
| 22 | even asphere | 107.026046 | -12.5 | 1.5603261 | fused silica, semi-diameter 77.379 |
| 23 | sphere | 1144.45984 | -50.1326 | air | semi-diameter 93.528 |
| 24 | sphere | 110.85976 | -12.5 | 1.5603261 | fused silica, semi-diameter 94.408 |
| 25 | sphere | 213.2482 | -26.1588 | air | semi-diameter 121.413 |
| 26 | sphere | 155.15866 | 26.1588 | mirror | concave mirror, semi-diameter 124.079 |
| 27 | sphere | 213.2482 | 12.5 | 1.5603261 | fused silica, semi-diameter 121.279 |
| 28 | sphere | 110.85976 | 50.1326 | air | semi-diameter 94.366 |
| 29 | sphere | 1144.45984 | 12.5 | 1.5603261 | fused silica, semi-diameter 93.59 |
| 30 | even asphere | 107.026046 | 236.5116 | air | semi-diameter 78.711 |
| 31 | sphere | infinity | -64.0489 | mirror | plane folding mirror, 45 degrees in the real lens, semi-diameter 80.845 |
| 32 | sphere | 3037.95158 | -22.3312 | 1.5603261 | fused silica, semi-diameter 81.395 |
| 33 | sphere | 259.31045 | -1 | air | semi-diameter 84.258 |
| 34 | sphere | -470.92323 | -24.545 | 1.5603261 | fused silica, semi-diameter 91.158 |
| 35 | sphere | 700.75092 | -1 | air | semi-diameter 92.143 |
| 36 | sphere | -228.28898 | -45.9798 | 1.5603261 | fused silica, semi-diameter 94.586 |
| 37 | sphere | -4362.49907 | -1 | air | semi-diameter 91.793 |
| 38 | sphere | -147.00156 | -50 | 1.5603261 | fused silica, semi-diameter 87.42 |
| 39 | even asphere | -505.438519 | -13.1758 | air | semi-diameter 77.709 |
| 40 | sphere | 810.59426 | -12.5 | 1.5603261 | fused silica, semi-diameter 76.617 |
| 41 | even asphere | -96.147375 | -40.9252 | air | semi-diameter 67.165 |
| 42 | sphere | -2113.41076 | -12.5 | 1.5603261 | fused silica, semi-diameter 70.138 |
| 43 | even asphere | -144.960906 | -16.1803 | air | semi-diameter 73.606 |
| 44 | sphere | -562.31334 | -30.6877 | 1.5603261 | fused silica, semi-diameter 75.291 |
| 45 | sphere | 1126.64825 | -80.2339 | air | semi-diameter 81.957 |
| 46 | even asphere | -3405.414609 | -22.6585 | 1.5603261 | fused silica, semi-diameter 119.099 |
| 47 | sphere | 586.42327 | -1 | air | semi-diameter 121.813 |
| 48 | sphere | -361.03935 | -33.1534 | 1.5603261 | fused silica, semi-diameter 134.636 |
| 49 | sphere | -3170.02757 | -1 | air | semi-diameter 135.165 |
| 50 | sphere | -310.02927 | -49.2493 | 1.5603261 | fused silica, semi-diameter 138.46 |
| 51 | even asphere | 809.56583 | -9.8682 | air | semi-diameter 137.458 |
| 52 | sphere | infinity | -5.3722 | air | stop, semi-diameter 134.639 |
| 53 | sphere | -777.31707 | -35.8824 | 1.5603261 | fused silica, semi-diameter 133.952 |
| 54 | sphere | 1312.61222 | -1.0007 | air | semi-diameter 131.798 |
| 55 | sphere | -319.73575 | -35.9439 | 1.5603261 | fused silica, semi-diameter 123.507 |
| 56 | sphere | 3225.49072 | -1 | air | semi-diameter 120.74 |
| 57 | sphere | -130.4953 | -28.495 | 1.5603261 | fused silica, semi-diameter 95.63 |
| 58 | even asphere | -196.7895749 | -1 | air | semi-diameter 88.921 |
| 59 | sphere | -95.22134 | -34.3036 | 1.5603261 | fused silica, semi-diameter 76.079 |
| 60 | even asphere | -216.9390336 | -1 | air | semi-diameter 66.955 |
| 61 | sphere | -61.85167 | -50 | 1.5603261 | fused silica, semi-diameter 49.647 |
| 62 | sphere | infinity | -1 | 1.4368163 | water, semi-diameter 16.616 |
| 63 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.81812E-08 | 6.03387E-13 | 3.16794E-16 | -3.45599E-20 | 1.67268E-24 | 0 |
| 15 | 0 | -1.14607E-08 | 4.60861E-13 | -1.61766E-17 | -5.41414E-24 | 5.36076E-27 | -1.16131E-31 |
| 20 | 0 | 1.2953E-08 | 2.7932E-13 | -1.95862E-17 | 6.49032E-22 | -1.02409E-26 | -4.0645E-32 |
| 22 | 0 | -8.88014E-08 | -3.40911E-12 | -1.98985E-16 | -1.45801E-20 | -9.23066E-26 | -1.3073E-28 |
| 30 | 0 | -8.88014E-08 | -3.40911E-12 | -1.98985E-16 | -1.45801E-20 | -9.23066E-26 | -1.3073E-28 |
| 39 | 0 | -3.21829E-08 | 4.08976E-13 | 9.4619E-17 | -1.12686E-20 | 1.09349E-24 | -2.30304E-29 |
| 41 | 0 | -1.40846E-08 | 3.73235E-12 | 5.7817E-17 | 4.02044E-20 | 1.81116E-24 | -3.46502E-28 |
| 43 | 0 | 3.76564E-08 | 2.04565E-12 | 6.72661E-17 | 3.35779E-21 | -5.51576E-25 | 2.95829E-28 |
| 46 | 0 | 1.54429E-08 | -1.52631E-13 | -1.17235E-17 | -3.02626E-22 | -2.0507E-28 | 3.61487E-31 |
| 51 | 0 | -9.78469E-09 | 2.15545E-14 | -2.66488E-17 | 1.19902E-21 | -2.50321E-26 | 2.10016E-31 |
| 58 | 0 | 2.76215E-09 | -4.06793E-12 | 4.51389E-16 | -5.07074E-20 | 1.83976E-24 | -6.22513E-29 |
| 60 | 0 | -1.08228E-07 | -9.51194E-12 | 1.14605E-15 | -1.274E-19 | 1.59438E-23 | -5.73173E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 81.9091 in front of surface 1 | -1 | mm | 0.003 | printed | Tables 4 and 5 in text.md |
| m | magnification | printed as beta, without sign | 0.25 |  | 0.0005 | printed | Tables 4 and 5 in text.md |
| h | height of the image | chief ray from the object height 60.033, printed as semi-diameter of the image | 15.01 | mm | 0.02 | printed | Tables 4 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two folding mirrors stand at 45 degrees in the real lens. Here the light is reflected straight
  back, so that all surfaces share one axis. This changes nothing in the image. Turn both by 45
  degrees to see the real path.
- Surfaces 27 to 30 are surfaces 25 to 22 in the opposite direction.
- The field used in the scanner is 26 mm x 4 mm on the wafer and lies off the axis, so that the
  light passes the folding mirrors.
- Rays traced over the whole field at the printed numerical aperture meet within 0.002 mm (rms) and
  reach the printed semi-diameters. At the edge of the field the calculated beam is 3 to 5 percent
  larger in the first lenses.
- The table prints the index with a minus sign where the light runs back. The sign is left out here.
- Table 5 also has columns of zeros (C7 to C9), left out here.
- The patent also prints four mirror coatings for 193 nm (tables 1 to 3).
- The table was read by an AI from the text of the patent and traced before it was taken.
