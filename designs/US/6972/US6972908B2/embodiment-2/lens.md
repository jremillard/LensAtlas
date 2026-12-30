# Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled)

- lens: US6972908B2/embodiment-2
- source: US6972908B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 275
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens including cemented lens
component". It has 6 elements and 4 aspheric surfaces. The focal length is 100 to 275 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses K for 1 + K; its K is reduced by 1 here.
- All lengths are given for a shortest focal length of 100, as in the patent.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated paraxial focus. The notes give the printed
  distance.

| position | focal length | d4 | d10 | d14 |
|---|---|---|---|---|
| 1 | 100 | 147.65 | 37.25 | 10.83957 |
| 2 | 275 | 20.18 | 173.59 | 13.90982 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -230.6 | 14.86 | 1.51 / 56.3 | element 1, asphere |
| 2 | 69.8 | 21.62 | air | asphere |
| 3 | 105 | 31.07 | 1.81 / 39.6 | element 2 |
| 4 | 220.4 | d4 | air |  |
| 5 | infinity | -7.91 | air | stop |
| 6 | 59.6 | 39.37 | 1.57 / 58.6 | element 3, asphere |
| 7 | -122.5 | 3.86 | air | asphere |
| 8 | -572.8 | 39.57 | 1.86 / 23.8 | element 4 |
| 9 | 94.1 | 19.3 | 1.84 / 37.1 | element 5 |
| 10 | 70.3 | d10 | air |  |
| 11 | 190.4 | 42.46 | 1.51 / 56.3 | element 6 |
| 12 | -260.9 | 19.3 | air |  |
| 13 | infinity | 9.65 | 1.52 / 64.2 | cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.9378E-07 | 4.8263E-07 | -6.2736E-10 | -9.8347E-11 | 1.3585E-12 | -3.2037E-14 | 4.713E-16 | -2.0994E-18 |
| 2 | -0.0009 | -5.3754E-07 | 1.8091E-07 | 9.2254E-10 | 1.43E-10 | -7.3938E-13 | -1.3288E-13 | 1.3059E-15 | 1.8288E-18 |
| 6 | -0.0001 | 0 | -9.6071E-08 | 0 | 3.8198E-10 | 0 | -1.2292E-13 | 0 | 1.3759E-16 |
| 7 | 0.0001 | 0 | 1.4916E-06 | 0 | 6.635E-10 | 0 | -5.3838E-13 | 0 | 8.354E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 5 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 275 | mm | 5 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the refractive indices with two decimals only. So the focal lengths come out 1.6
  to 1.7 % longer than printed and the image falls 1.4 to 4.4 mm behind the printed distance of 9.48
  mm (at this scale, for 100 mm focal length).
- The aspheric terms belong to the scaled lens. The sharpness on the axis shows this.
- The table was read by an AI from the text of the patent and traced before it was taken.
