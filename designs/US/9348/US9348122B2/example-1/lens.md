# Projection lens with an image of the display inside, 16 elements

- lens: US9348122B2/example-1
- source: US9348122B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image of the display inside by Young Optics from the patent "Projection
lens including first lens group and second lens group and projection device including planar
reflector". It has 16 elements with 8 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700.83 from surface 1.
- Stop: 17.3 behind surface 16, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.489107 | 3.9 | 1.491756 / 57.4408 | asphere |
| 2 | 13.757502 | 7.765541 | air | asphere |
| 3 | 34.511684 | 3.303004 | 1.805181 / 25.4254 |  |
| 4 | 21.486654 | 11.390752 | air |  |
| 5 | -183.630617 | 12 | 1.48749 / 70.4058 |  |
| 6 | -12.390128 | 0.2 | air |  |
| 7 | -10.246789 | 8.535861 | 1.525279 / 55.9508 | asphere |
| 8 | -7.029546 | 0.235387 | air | asphere |
| 9 | 10.040825 | 11.127453 | 1.525279 / 55.9508 | asphere |
| 10 | 4.729779 | 27.998359 | air | asphere |
| 11 | -49.532899 | 8.064895 | 1.525279 / 55.9508 | asphere |
| 12 | -37.402427 | 0.2 | air | asphere |
| 13 | -1632.393525 | 14.38375 | 1.5168 / 64.1673 |  |
| 14 | -44.600542 | 4.11103 | air |  |
| 15 | 157.420246 | 13.651635 | 1.72342 / 37.9556 |  |
| 16 | -81.124413 | 35.236432 | air |  |
| 17 | -33.544687 | 4.890748 | 1.72342 / 37.9556 |  |
| 18 | -131.307927 | 0.2 | air |  |
| 19 | 23.978148 | 3.853042 | 1.56384 / 60.7989 |  |
| 20 | 34.781823 | 3.635505 | 1.7495 / 34.82 |  |
| 21 | 21.139548 | 5.513735 | 1.48749 / 70.4058 |  |
| 22 | -76.144112 | 0.2 | air |  |
| 23 | 48.59638 | 4.142093 | 1.80107 / 34.9739 |  |
| 24 | 11.801538 | 5.251584 | 1.48749 / 70.4058 |  |
| 25 | -255.540998 | 0.2 | air |  |
| 26 | 19.249738 | 5.224761 | 1.5168 / 64.1673 |  |
| 27 | -16.849674 | 2.784662 | 1.7495 / 34.82 |  |
| 28 | -46.302428 | 21.495 | air |  |
| 29 | infinity | 1.05 | 1.5069 / 63.1029 | plane plate |
| 30 | infinity | 1.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.362018 | 4.335E-06 | 3.66E-09 | -4.2779E-12 | 2.681E-15 | 0 | 0 | 0 |
| 2 | -0.912538 | -2.1223E-05 | -4.985E-09 | -2.2464E-13 | 5.703E-15 | 0 | 0 | 0 |
| 7 | -11.362718 | -3.4326E-04 | 6.439E-06 | -8.3132E-08 | 6.834E-10 | -3.114E-12 | 5.873E-15 | 0 |
| 8 | -1.649854 | -1.5768E-04 | 3.443E-07 | 3.005E-09 | -2.299E-11 | 1.691E-13 | -5.0467E-16 | 0 |
| 9 | -3.091746 | 1.16E-04 | -6.7682E-07 | 2.519E-09 | -6.0638E-12 | 8.028E-15 | -4.3174E-18 | 0 |
| 10 | -3.208106 | 1.439E-04 | -1.1061E-06 | 5.182E-09 | -1.4034E-11 | 1.505E-14 | 9.88E-18 | -2.5134E-20 |
| 11 | 3.751516 | -7.0385E-06 | 3.372E-09 | 2.067E-11 | 1.895E-13 | -5.0396E-16 | 3.961E-19 | 0 |
| 12 | 0.603367 | -3.1044E-06 | 3.096E-09 | 1.349E-11 | -1.7965E-15 | 1.827E-17 | -3.1971E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the paraxial image behind the last surface | screen at the printed distance | 1.1 | mm | 0.2 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display (S1) to the plane mirror (S32). Here the order is
  turned round, so surface 1 is S31 of the patent and surface 30 is S2; radii and aspheric terms
  change their signs.
- A plane mirror 46 in front of surface 1 folds the light to the screen, 654.83 further on. It is
  left out here: the screen is 700.83 in front of surface 1.
- Stop: the text does not give its place. It is put where a ray that leaves the display parallel to
  the axis crosses the axis; projectors with a prism in front of the display are usually built so.
- The table was read by an AI from the text of the patent and traced before it was taken.
