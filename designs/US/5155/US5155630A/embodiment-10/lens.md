# Video lens, 8 elements, 9.25 to 70 mm, f/2.4 to 1.43

- lens: US5155630A/embodiment-10
- source: US5155630A
- example: Table 10, Embodiment 10 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 70
- f_number: 2.4 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.25 to 70 mm at f/2.4 to 1.43. The table gives 3 positions.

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
| 1 | 70 | 2.4 | 41.678 | 3 | 14 | 7 | 9.008856 |
| 2 | 25 | 1.64 | 24.947 | 19.821 | 9.353 | 11.647 | 8.911065 |
| 3 | 9.25 | 1.43 | 2 | 42.768 | 11.959 | 9.041 | 8.91103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.739 | 1.8 | 1.84666 / 23.82 | element 1 |
| 2 | 26.058 | 1.7 | air |  |
| 3 | 27.829 | 5.9 | 1.7725 / 49.77 | element 2 |
| 4 | -6754.929 | d4 | air |  |
| 5 | -50.826 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 10.699 | 2.8 | air | asphere |
| 7 | 18.421 | 3.4 | 1.84666 / 23.82 | element 4 |
| 8 | 41.123 | d8 | air |  |
| 9 | infinity | 1.9 | air | stop |
| 10 | 150.929 | 3.3 | 1.7425 / 52.47 | element 5, asphere |
| 11 | -45.612 | d11 | air |  |
| 12 | 40.447 | 1.7 | 1.84666 / 23.82 | element 6 |
| 13 | 15.287 | 5.7 | 1.691 / 54.75 | element 7 |
| 14 | -28.959 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.0698E-04 | 1.0683E-06 | -4.2375E-08 | 5.0598E-10 | -2.9087E-12 |
| 10 | 0 | -2.7597E-05 | 4.4716E-07 | -9.8689E-09 | 9.2844E-11 | -3.2811E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Table 10, Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Table 10, Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Table 10, Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 69.693). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
