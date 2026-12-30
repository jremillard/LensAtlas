# Eyepiece for an electronic viewfinder, 4 elements, 17.44 mm

- lens: US12379584B2/example-1
- source: US12379584B2
- example: Example 1, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.44
- half_field_deg: 19.79
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the electronic viewfinder of a camera, by Fujifilm. It has 4 lens elements and 8
aspheric surfaces. The lenses move together to set the sight of the user, and the pupil lies 15 mm
behind the last cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop
  for drawings.
- Field: object heights up to 6.43.
- No image: the light leaves at -1, -5.5 and +3.5 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m and 0.182 m in front of the eye; 0.286 m behind it. The last surface is the
  pupil of the eye.

| position | d4 | d12 |
|---|---|---|
| 1 | 3.0018 | 1.6685 |
| 2 | 1.6433 | 3.027 |
| 3 | 4.3603 | 0.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.519 / 64.9 | cover glass |
| 2 | infinity | 4 | air |  |
| 3 | infinity | 0.5 | 1.519 / 64.9 | cover glass |
| 4 | infinity | d4 | air |  |
| 5 | 26.6951 | 6.0777 | 1.76968 / 49.39 | element 1, asphere |
| 6 | -10.5273 | 1.3526 | air | asphere |
| 7 | -9.9575 | 1.8026 | 1.63351 / 23.63 | element 2, asphere |
| 8 | 74.5496 | 1.11 | air | asphere |
| 9 | -17.116 | 4.8426 | 1.535 / 55.73 | element 3, asphere |
| 10 | -12.1495 | 0.3 | air | asphere |
| 11 | -114.0505 | 4.181 | 1.535 / 55.73 | element 4, asphere |
| 12 | -17.9565 | d12 | air | asphere |
| 13 | infinity | 0.8 | 1.49023 / 57.5 | cover glass |
| 14 | infinity | 15 | air | to the image |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.2215025E-04 | -2.1984564E-07 | 1.4022065E-07 | -6.1143437E-09 | 8.9077665E-11 | 7.704386E-13 | -3.7728245E-14 | 4.0369146E-16 | -1.4404515E-18 |
| 6 | 0 | 9.9635493E-05 | 4.3890891E-06 | -9.9533195E-08 | 6.8353377E-10 | 1.0443401E-11 | -7.4610921E-14 | -1.9808673E-15 | 2.0337601E-17 | -2.0805734E-20 |
| 7 | 0 | -5.5763504E-05 | 9.1770418E-06 | -2.411142E-07 | 3.4920385E-09 | -1.2655313E-11 | -3.2531904E-13 | 2.0231416E-15 | 3.8147459E-17 | -3.2153155E-19 |
| 8 | 0 | -1.2080732E-04 | 6.455739E-07 | -3.4873291E-09 | 1.7459234E-11 | 1.8349929E-13 | -3.3536051E-15 | -1.1294329E-17 | 3.0323927E-19 | -1.0857499E-21 |
| 9 | 0 | 3.7526476E-04 | -7.8645036E-07 | -2.3256841E-09 | -1.3732449E-11 | -5.0800256E-13 | 3.5587135E-15 | 1.9885534E-17 | 8.6231155E-21 | -8.4287271E-22 |
| 10 | 0 | 5.9275989E-05 | 3.1032142E-06 | -1.8330736E-08 | -8.6206603E-11 | 7.3443197E-13 | 4.3274512E-15 | 4.1566534E-18 | -5.0259859E-19 | 2.2612567E-21 |
| 11 | 0 | -1.7046978E-04 | 1.4398468E-06 | -1.9447871E-08 | 1.7006082E-10 | -4.2335586E-14 | -5.5268685E-15 | 1.5603745E-17 | -3.2285316E-20 | 2.768312E-22 |
| 12 | 0 | -6.458934E-05 | -8.3599198E-07 | 1.5473051E-08 | -7.5163931E-11 | -1.6411089E-13 | 4.6715948E-15 | -1.2461897E-17 | -1.3166485E-19 | 6.3236494E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.44 | mm | 0.02 | printed | table 2 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | table 2 in text.md |
| f_2 | focal length | position 2 | 17.44 | mm | 0.02 | printed | table 2 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -5.5 | 1/m | 0.4 | printed | table 2 in text.md |
| f_3 | focal length | position 3 | 17.44 | mm | 0.02 | printed | table 2 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 3.5 | 1/m | 0.1 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the display, on surface 1.
- The patent prints the whole apparent field for each setting; at position 1 it is 39.57 degrees.
- KA of the patent is 1 plus the usual conic constant.
- At -5.5 diopters the table gives about -5.2 at the pupil: the patent seems to count the distance
  from the focal point of the eyepiece, not from the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
