# Zoom lens for a digital camera, 9 elements, 4.45 to 12.7 mm, f/2.6 to 2.87

- lens: US6452729B2/example-5
- source: US6452729B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.6 to 2.87
- half_field_deg: 38.35 to 14.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a digital camera. 9 elements, 3 aspheric surfaces. A negative front
group, then groups that move in front of a small image sensor with a cover plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.6 | 38.35 | 12.771 | 0.9 | 1.643 | 1.2007 |
| 2 | 7.8 | 2.77 | 23.45 | 4.939 | 1.497 | 4.972 | 1.2024 |
| 3 | 12.7 | 2.87 | 14.85 | 1 | 1.94 | 10.367 | 1.2042 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.204 | 0.8 | 1.85000 / 40.04 | element 1 |
| 2 | 5.369 | 3.022 | air |  |
| 3 | -29.266 | 0.8 | 1.5220 / 52.20 | element 2, asphere |
| 4 | 9.534 | 1.249 | air | asphere |
| 5 | 12.353 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 53.629 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 10.266 | 1.683 | 1.7433 / 49.22 | element 4 |
| 9 | 65.992 | 0.1 | air |  |
| 10 | 6.571 | 2.168 | 1.78831 / 47.32 | element 5 |
| 11 | 23.153 | 0.489 | air |  |
| 12 | 82.936 | 0.8 | 1.84666 / 23.82 | element 6 |
| 13 | 4.577 | 0.891 | air |  |
| 14 | 6.798 | 1.583 | 1.7859 / 43.93 | element 7 |
| 15 | -210.198 | d15 | air |  |
| 16 | 1733.884 | 1 | 1.84666 / 23.82 | element 8 |
| 17 | 18.608 | d17 | air | asphere |
| 18 | 38.411 | 1.8 | 1.7433 / 49.22 | element 9 |
| 19 | -14.382 | 1.5 | air |  |
| 20 | infinity | 2 | 1.51680 / 64.20 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.5089E-04 | -2.0026E-05 | 2.7636E-07 |
| 4 | 0 | 3.681E-04 | -2.7602E-05 | 8.4054E-08 |
| 17 | 0 | 9.6706E-04 | 3.9808E-05 | -2.8248E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2000 for the thickness of the plate (surface 20). It is 2.000, as in all other
  examples.
- The patent does not print the distance of the image. The last thickness is calculated: 1.201,
  1.202, 1.204 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
