# Viewfinder eyepiece, 5 elements, 20.35 mm

- lens: US12535651B2/example-2
- source: US12535651B2
- example: Numerical Example 2, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.35
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and ten aspheric surfaces. The focal
length is 20.35 mm. The table gives 3 positions.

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
| 1 | 20.35 | 5.5787 |
| 2 |  | 4.0621 |
| 3 |  | 6.9622 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -21.4116 | 4.3502 | 1.535 / 55.73 | element 1, asphere |
| 4 | -12.2794 | 0.3 | air | asphere |
| 5 | 253.7432 | 6.398 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -16.1168 | 3.1271 | air | asphere |
| 7 | -9.2687 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -178.1013 | 0.6943 | air | asphere |
| 9 | -49.9244 | 6.5 | 1.535 / 55.73 | element 4, asphere |
| 10 | -15.1192 | 0.3 | air | asphere |
| 11 | -799.7004 | 2.948 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -36.47535 | 25 | air | asphere |
| 13 | infinity | -998.6825 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.1026E-05 | -4.7434E-06 | 7.858E-08 | -2.6084E-10 | -3.3095E-13 |
| 4 | 0 | 2.8829E-04 | -1.6986E-06 | 6.1042E-09 | 1.3615E-10 | -5.9818E-13 |
| 5 | -4376.1 | 8.5694E-05 | -5.228E-07 | 1.5154E-09 | -3.9223E-12 | -2.322E-15 |
| 6 | 0.40087 | -1.435E-05 | 1.5478E-06 | -1.1483E-08 | 3.4617E-11 | 8.6243E-15 |
| 7 | -0.49383 | 1.8529E-04 | 2.6856E-07 | -7.6943E-09 | 4.159E-11 | 0 |
| 8 | 0 | 3.5753E-05 | -2.981E-07 | 9.8138E-10 | -3.3332E-12 | 9.3213E-15 |
| 9 | 0 | 2.1476E-04 | -2.0268E-06 | 6.6409E-09 | 8.3988E-12 | -7.0648E-14 |
| 10 | 0.025813 | 9.0329E-05 | -8.8001E-08 | -3.4411E-09 | 3.0144E-11 | -6.4079E-14 |
| 11 | 0 | -1.5856E-04 | 4.8881E-07 | 2.3721E-09 | -1.6234E-11 | 1.5164E-14 |
| 12 | -0.093079 | -1.2274E-04 | 5.4576E-07 | -5.675E-10 | -2.3265E-14 | -9.667E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.35 | mm | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.40 and 2.40 dioptres
  in the three positions. The patent prints -1, -4.4 and 2.4.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.2 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
