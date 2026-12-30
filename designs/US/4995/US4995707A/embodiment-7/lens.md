# Zoom lens for a video camera, 7 elements, 9 to 54 mm, f/2.8

- lens: US4995707A/embodiment-7
- source: US4995707A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a video camera, with a picture height of 4.2 mm. 7 elements, 3 aspheric
surfaces. The parts in front of the stop move, the group behind it stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d7 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 2.454 | 2.26 | 48.186 | 13.5909 |
| 2 | 22 | 2.8 | not given | 30.162 | 8.033 | 14.434 | 13.591 |
| 3 | 54 | 2.8 | 4.45 | 49.345 | 2.311 | 1.263 | 13.5906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2936 | 1.9999 | 1.80518 / 25.43 | element 1 |
| 2 | 29.2889 | 11.9987 | 1.56965 / 49.33 | element 2 |
| 3 | -237.4779 | d3 | air |  |
| 4 | -32.5041 | 1.3398 | 1.88300 / 40.78 | element 3 |
| 5 | 22.9554 | d5 | air | asphere |
| 6 | 1181.7011 | 2.4984 | 1.84666 / 23.78 | element 4 |
| 7 | -48.5476 | d7 | air |  |
| 8 | infinity | 1.7728 | air | stop |
| 9 | 7.6872 | 7.091 | 1.74950 / 35.27 | element 5 |
| 10 | -59.3248 | 0.9925 | air |  |
| 11 | -8.3538 | 0.3666 | 1.84666 / 23.78 | element 6 |
| 12 | 6.3068 | 1.8108 | air | asphere |
| 13 | 10.6274 | 3.1079 | 1.60311 / 60.70 | element 7 |
| 14 | -8.0215 | d14 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -3.8647E-05 | -1.1873E-07 | 5.3843E-10 |
| 12 | 0 | 7.5376E-04 | -2.2689E-05 | -1.3258E-06 |
| 14 | 0 | -2.6537E-04 | 5.5922E-06 | 2.9573E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.75376E-5 for E (A4) of surface 12. It is 0.75376E-3: with it the blur on the
  axis at full aperture falls from 0.36 mm to 0.01 mm at all three positions.
- The patent does not print the distance of the image. The last thickness is calculated: 13.591,
  13.591, 13.591 mm at the 3 positions. It stays the same, which supports the table.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
