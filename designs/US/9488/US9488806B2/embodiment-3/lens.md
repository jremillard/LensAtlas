# Camera lens, 6 elements, 4.94 mm, f/2.3

- lens: US9488806B2/embodiment-3
- source: US9488806B2
- example: Embodiment 3, Tables 5 and 6, in text.md
- type: camera lens, prime
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9414
- f_number: 2.3
- half_field_deg: 33.105
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung with one aspheric plastic lens and five glass lenses, for a sensor that
also sees near infrared.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.7636 | 1.9428 | 1.89 / 26.28 | element 1 |
| 2 | 17.5549 | 0.1 | air |  |
| 3 | 4.6761 | 0.8752 | 1.53 / 55.86 | element 2, asphere |
| 4 | 1.9505 | 3.0346 | air | asphere |
| 5 | infinity | 0.8711 | air | stop |
| 6 | -7.4545 | 0.7059 | 1.93 / 21.73 | element 3 |
| 7 | 10.6943 | 2.5216 | 1.68 / 56.68 | element 4 |
| 8 | -4.5905 | 0.0854 | air |  |
| 9 | 22.9426 | 2.05 | 1.7 / 55.46 | element 5 |
| 10 | -11.1678 | 0.0807 | air |  |
| 11 | 16.6637 | 1.4877 | 1.7 / 55.58 | element 6 |
| 12 | -47.6958 | 2.345 | air |  |
| 13 | infinity | 0.8 | 1.517 / 64.2 | filter or cover glass |
| 14 | infinity | 3.0999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.0346 | 3E-04 | 0 | 0 |
| 4 | -0.0554 | 2E-03 | -1.2E-03 | 2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9414 | mm | 0.0198 | printed | lens table of Embodiment 3, Tables 5 and 6 in text.md |
| im | paraxial image distance from the last surface |  | 3.0999 | mm | 0.04 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 begins a plane plate 0.8 mm thick, for which the table prints no glass. The file takes
  1.517 / 64.2, the usual filter glass. Without a glass the image would lie 0.25 to 0.3 mm before
  its printed place.
- The printed half field is 33 degrees. In the table with its rounded aspheric terms, light beyond
  about 27 degrees misses surface 4, whose radius is only as large as the light is high there.
- The table was read by an AI from the text of the patent and traced before it was taken.
