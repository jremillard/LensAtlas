# Viewfinder eyepiece, 5 elements, 20.38 mm

- lens: US12535651B2/example-8
- source: US12535651B2
- example: Numerical Example 8, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.38
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.38 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 8.2.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 |
|---|---|---|
| 1 | 20.38 | 5.1426 |
| 2 |  | 3.679 |
| 3 |  | 6.5003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -16.2571 | 4.4746 | 1.535 / 55.73 | element 1, asphere |
| 4 | -12.4055 | 0.3 | air | asphere |
| 5 | 75 | 6.4 | 1.76802 / 49.24 | element 2 |
| 6 | -17.8934 | 3.1018 | air | asphere |
| 7 | -9.4869 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -140.0591 | 0.7109 | air | asphere |
| 9 | -48.3725 | 6.4262 | 1.535 / 55.73 | element 4, asphere |
| 10 | -15.3112 | 0.3 | air | asphere |
| 11 | -5000 | 3.167 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -35.66786 | 25 | air | asphere |
| 13 | infinity | -998.7381 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.1904E-04 | -4.9314E-06 | 8.2046E-08 | -4.3877E-10 | 5.8254E-13 |
| 4 | 0 | 3.4328E-04 | -2.3764E-06 | 1.9799E-08 | 4.9162E-11 | -5.1863E-13 |
| 6 | 0.055765 | -7.0951E-05 | 1.681E-06 | -1.2964E-08 | 3.763E-11 | 0 |
| 7 | -0.53707 | 1.4637E-04 | 4.7023E-07 | -9.7919E-09 | 4.3134E-11 | 0 |
| 8 | 0 | 5.1617E-05 | -3.2981E-07 | -3.6264E-10 | 7.3243E-12 | -1.3167E-14 |
| 9 | 0 | 1.9185E-04 | -1.4681E-06 | 2.8358E-09 | 1.7211E-11 | -7.0509E-14 |
| 10 | 0.062569 | 9.2833E-05 | -1.8628E-07 | -1.3749E-09 | 1.6213E-11 | -3.1295E-14 |
| 11 | 0 | -1.0049E-04 | 7.3982E-08 | 2.2361E-09 | -3.5927E-12 | -1.2787E-14 |
| 12 | -7.3906 | -9.8835E-05 | 2.3404E-07 | 1.7403E-10 | 3.2301E-12 | -1.5556E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.38 | mm | 0.02 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.5 degrees.
- The text prints A8 of surface 9 as -2.8358E-09. With the other sign, light from the pupil at 18
  and 21.75 degrees comes together on the display, at the edge at a height of 8.21, half of the
  printed diagonal of 16.4; as printed it does not get through. The examples like it have a plus
  sign too. The file has +2.8358E-09.
- The table was read by an AI from the text of the patent and traced before it was taken.
