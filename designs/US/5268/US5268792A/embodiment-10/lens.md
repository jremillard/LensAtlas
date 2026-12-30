# Compact zoom lens for 35 mm film, f = 29 to 38.6 mm

- lens: US5268792A/embodiment-10
- source: US5268792A
- example: Tenth embodiment, Tables 10-A to 10-C
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 38.598
- f_number: 5.79 to 6.3
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Five lenses, like the ninth embodiment with one lens less
in front. The stop stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, diameter 6.4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 | VAS_4 |
|---|---|---|---|---|---|---|
| 1 | 29 | 6.2 | 5.906 | 0.137 | 16.8 | 6 |
| 2 | 38.598 | 5.79 | 4.562 | 7.453 | 6.262 | 16.538 |
| 3 | 32.999 | 6.3 | 5.267 | 2.985 | 12.412 | 10.389 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.012 | 1 | 1.80831 / 46.5 | TAF3 |
| 2 | 474.104 | VAS_1 | air |  |
| 3 | 58.005 | 2.7 | 1.57829 / 41.5 | FL7 |
| 4 | -19.016 | 0.2 | air |  |
| 5 | 13.636 | 3 | 1.48914 / 70.4 | FC5 |
| 6 | -20.931 | 2.5 | 1.81265 / 25.5 | FD6 |
| 7 | -104.385 | VAS_2 | air |  |
| 8 | infinity | VAS_3 | air | aperture stop |
| 9 | -10.036 | 1.2 | 1.49354 / 57.4 | ACRYLIC, asphere |
| 10 | -23.395 | VAS_4 | air |  |
| 11 | infinity | 4.999 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -9.612E-05 | -1.974E-06 | 3.889E-08 | -7.506E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 38.598 | mm | 0.154 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 32.999 | mm | 0.132 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- The first focal length is printed as 28.100. The table gives 29.003, and the ninth and eleventh
  embodiments have 29.000, so 29.1 or 29.0 is meant; 29.0 is taken.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
