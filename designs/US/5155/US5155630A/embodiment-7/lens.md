# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.87 to 1.43

- lens: US5155630A/embodiment-7
- source: US5155630A
- example: Table 7, Embodiment 7 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.87 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.87 to 1.43. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 1.87 | 33.841 | 2.7 | 10.1 | 7 | 7.290869 |
| 2 | 19 | 1.64 | 17.447 | 19.094 | 7.458 | 9.642 | 7.311339 |
| 3 | 9.28 | 1.43 | 2.001 | 34.54 | 9.011 | 8.089 | 7.319089 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.547 | 1.8 | 1.84666 / 23.83 | element 1 |
| 2 | 22.87 | 1.3 | air |  |
| 3 | 24.162 | 6 | 1.7725 / 49.77 | element 2 |
| 4 | 487.593 | d4 | air |  |
| 5 | -62.999 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.821 | 3.2 | air | asphere |
| 7 | 17.131 | 2.7 | 1.84666 / 23.82 | element 4 |
| 8 | 35.146 | d8 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 67.178 | 3.1 | 1.67 / 57.07 | element 5 |
| 11 | -43.313 | d11 | air | asphere |
| 12 | 59.009 | 1.4 | 1.84666 / 23.82 | element 6 |
| 13 | 13.829 | 5.2 | 1.7725 / 49.77 | element 7 |
| 14 | -26.404 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -2.0744 | 1.7008E-04 | -1.3234E-07 | -3.1991E-09 |
| 11 | -3.168 | 2.4628E-05 | 1.0635E-07 | -2.4008E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 7, Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 7, Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 7, Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- A_4 of surface 6 = 0.17008 x 10^-4 is printed; 0.17008 x 10^-3 (as in embodiment 8) is used: with
  the printed value the light misses the focus by millimetres at full aperture, with the changed one
  all three zoom positions are sharp.
- A_10 and A_12 of surface 11 are printed with exactly the digits of surface 10 of embodiment 4
  (0.41035 x 10^-9 and -0.22528 x 10^-11), a copying fault of the table. They are left out;
  embodiment 8, which is nearly the same lens, has no such terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
