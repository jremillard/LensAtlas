# Projection lens for an excimer laser stepper with few lenses

- lens: US4948238A/embodiment-4
- source: US4948238A
- example: Fourth embodiment
- type: lithography, lenses
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.0
- magnification: -0.2
- numerical_aperture: 0.45
- wavelength_um: 0.193
- reading: AI

## Description

A reducing lens for 193 nm made of fused silica. Two negative lenses in front flatten the field; one
weak aspheric lens and the strong rear group work like a Schmidt camera, whose corrector removes
coma and spherical aberration. So seven lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 112.352 from surface 1.
- Stop: not given in the text. The image side is telecentric.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4480.716 | 57.718 | silica | asphere |
| 2 | 454.077 | 386.334 | air |  |
| 3 | -4709.995 | 22.256 | silica | asphere |
| 4 | 1649.148 | 296.127 | air |  |
| 5 | 2547.206 | 26.707 | silica | asphere |
| 6 | -661.2696 | 180.065 | air |  |
| 7 | 590.0694 | 53.909 | silica |  |
| 8 | -1050.142 | 16.682 | air |  |
| 9 | 273.9922 | 39.849 | silica |  |
| 10 | 892.8735 | 4.125 | air |  |
| 11 | 128.719 | 53.888 | silica |  |
| 12 | 232.1479 | 113.451 | air | asphere |
| 13 | -190.5371 | 13.884 | silica | asphere |
| 14 | 429.509 | 13.39284 | air |  |

silica: index 1.560769 at 193 nm. The patent does not name the material.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -109.36 | 1.387E-08 | -1.549E-12 | 8.326E-17 | -1.882E-20 |
| 3 | -3933.68 | -2.565E-08 | 3.056E-13 | -7.972E-18 | 3.337E-22 |
| 5 | 3.993 | -1.415E-09 | -5.25E-14 | -5.048E-19 | -1.293E-23 |
| 12 | -0.00887 | -1.399E-09 | -3.901E-13 | -2.368E-19 | 1.441E-22 |
| 13 | 5.798 | -8.44E-07 | 5.184E-10 | -2.209E-14 | -6.476E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text behind the table |
| f3 | focal length of the third lens, surfaces 5 and 6 | in air | 905.876 | mm | 7.2 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints d13 = 13.384. With 13.884 the focal length is 100.001 instead of 100.042 mm and
  the path difference on the axis falls from 1.2 to 0.03 waves, as small as in the second and third
  embodiments. No other change of one digit does this. So 13.884 is used.
- The printed focal length of the third lens, 905.876 mm, does not fit: surfaces 5 and 6 give 939.0
  mm, although the whole lens is right within 0.03 waves with them. The printed value seems to be
  wrong.
- Stop: the text says nothing about it. With a stop at surface 1 most light of the picture edge does not
  get through. If the middle rays leave parallel to the axis (telecentric), the whole picture up to
  10.6 mm is sharp within 1 µm (root mean square), so this is used here.
- Aperture: calculated from the printed numerical aperture of 0.45 at the image and the
  magnification.
- Object distance and image distance: the patent prints neither. The object distance used here gives
  the printed magnification of 1/5, and the last thickness is the paraxial image.
- The table was read by an AI from the text of the patent and traced before it was taken.
