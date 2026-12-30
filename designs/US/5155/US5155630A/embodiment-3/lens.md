# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.97 to 1.64

- lens: US5155630A/embodiment-3
- source: US5155630A
- example: Table 3, Embodiment 3 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.97 to 1.64
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.97 to 1.64. The table gives 3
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
| 1 | 52.5 | 1.97 | 31.561 | 2.1 | 10.7 | 7 | 7.839983 |
| 2 | 19 | 1.64 | 16.404 | 17.257 | 7.641 | 10.059 | 7.838849 |
| 3 | 9.28 | 1.64 | 2 | 31.661 | 9.294 | 8.406 | 7.838636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.336 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 21.978 | 1.9 | air |  |
| 3 | 23.754 | 5.9 | 1.7725 / 49.77 | element 2 |
| 4 | 984.659 | d4 | air |  |
| 5 | -56.18 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.852 | 4.6 | air | asphere |
| 7 | 20.512 | 2 | 1.84666 / 23.83 | element 4 |
| 8 | 41.367 | d8 | air |  |
| 9 | infinity | 1.7 | air | stop |
| 10 | 98.838 | 2.6 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -41.688 | d11 | air |  |
| 12 | 57.913 | 1.3 | 1.84666 / 23.83 | element 6 |
| 13 | 14.404 | 4.7 | 1.713 / 53.93 | element 7 |
| 14 | -23.1 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -3.2815 | 2.9195E-04 | -1.4455E-06 | -2.5552E-10 |
| 10 | -48.511 | -2.5784E-05 | 8.7098E-09 | -7.2676E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 3, Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 3, Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- r_10 is printed as -98.838. With +98.838 the printed focal lengths 52.5, 19.0 and 9.28 mm and the
  printed power of the third lens group (0.0261) come out exactly, and the image stays in place.
  +98.838 is used.
- A_8 of surface 10 = +0.72676 x 10^-9 is printed; -0.72676 x 10^-9 is used: with the printed value
  the light misses the focus by millimetres at full aperture, with the changed one all three zoom
  positions are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
