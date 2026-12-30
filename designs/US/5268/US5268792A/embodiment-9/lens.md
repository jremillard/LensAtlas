# Compact zoom lens for 35 mm film, f = 29 to 38.6 mm

- lens: US5268792A/embodiment-9
- source: US5268792A
- example: Ninth embodiment, Tables 9-A to 9-C
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 38.606
- f_number: 5.8 to 6.3
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Six lenses. The stop stands still while all three groups
move, so the F-number hardly changes. The rear lens is plastic with one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, diameter 6.1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 | VAS_4 |
|---|---|---|---|---|---|---|
| 1 | 29 | 6.2 | 3.063 | 0.276 | 15.8 | 6 |
| 2 | 38.606 | 5.8 | 2.039 | 7.69 | 4.854 | 16.946 |
| 3 | 33.002 | 6.3 | 2.541 | 3.119 | 11.377 | 10.423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.489 | 1 | 1.8393 / 37.3 | NBFD10 |
| 2 | -57.315 | 1.1 | air |  |
| 3 | -16.491 | 1 | 1.48914 / 70.4 | FC5 |
| 4 | -54.054 | VAS_1 | air |  |
| 5 | 46.985 | 2.7 | 1.59911 / 39.2 | F8 |
| 6 | -19.197 | 0.2 | air |  |
| 7 | 15.36 | 3 | 1.51872 / 64.2 | BSC7 |
| 8 | -16.215 | 2.5 | 1.81265 / 25.5 | FD6 |
| 9 | -53.873 | VAS_2 | air |  |
| 10 | infinity | VAS_3 | air | aperture stop |
| 11 | -10.944 | 1.2 | 1.49354 / 57.4 | ACRYLIC, asphere |
| 12 | -30.947 | VAS_4 | air |  |
| 13 | infinity | 5.001 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.197E-05 | -1.149E-06 | 6.871E-09 | 2.958E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 38.606 | mm | 0.154 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 33.002 | mm | 0.132 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
