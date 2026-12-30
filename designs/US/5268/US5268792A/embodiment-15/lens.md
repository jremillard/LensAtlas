# Compact zoom lens for 35 mm film, f = 36.2 to 53 mm

- lens: US5268792A/embodiment-15
- source: US5268792A
- example: Fifteenth embodiment, Tables 15-A to 15-C
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.215 to 53.012
- f_number: 4.53 to 6.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Five lenses. The rear lens is plastic with aspheric
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, diameter 9.5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 |
|---|---|---|---|---|---|
| 1 | 36.215 | 4.53 | 7.193 | 23.607 | 4.1 |
| 2 | 53.012 | 6.2 | 3.896 | 19.716 | 18.94 |
| 3 | 44.008 | 5.3 | 5.393 | 21.479 | 11.079 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.86 | 1.3 | 1.77621 / 49.6 | TAF1 |
| 2 | -231.77 | VAS_1 | air |  |
| 3 | -4330.81 | 2.7 | 1.51978 / 52.2 | CF6 |
| 4 | -21.296 | 0.2 | air |  |
| 5 | 18.105 | 3.4 | 1.57125 / 56.0 | BAC4 |
| 6 | -20.362 | 1 | 1.7231 / 29.5 | FD1 |
| 7 | -259.226 | 1 | air |  |
| 8 | infinity | VAS_2 | air | aperture stop |
| 9 | -10.849 | 1.6 | 1.49354 / 57.4 | ACRYLIC, asphere |
| 10 | -21.349 | VAS_3 | air |  |
| 11 | infinity | 6.898 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -1.767E-05 | -8.812E-08 | -1.331E-09 | 1.097E-11 | -1.726E-13 | 1.309E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.215 | mm | 0.145 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 53.012 | mm | 0.212 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 44.008 | mm | 0.176 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- Table 15-B puts A4 to A8 on S8 and A10 to A14 on S9. All belong to S8: then the light at the
  corner of the picture (26 to 30 degrees) comes together within 0.03 to 0.06 mm, with the terms on
  S9 it is spread over 0.4 to 4 mm.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
