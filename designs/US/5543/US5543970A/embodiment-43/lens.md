# Zoom lens, 7 elements, 6.7 to 37.9 mm, f/1.83 to 2.099

- lens: US5543970A/embodiment-43
- source: US5543970A
- example: Embodiment 43 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 37.9
- f_number: 1.83 to 2.099
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 6.7 to 37.9 mm at f/1.83 to 2.099. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.099 | 20.627 | 1.65 | 6 | 3.75 | 2.910709 |
| 2 | 18 | 2.087 | 12.167 | 10.109 | 2.689 | 7.061 | 2.912496 |
| 3 | 6.7 | 1.83 | 1.15 | 21.127 | 4.81 | 4.94 | 2.912157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.417 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 15.382 | 1.1 | air |  |
| 3 | 16.822 | 4.2 | 1.6968 / 56.47 | element 2 |
| 4 | -9389.667 | d4 | air |  |
| 5 | -46.261 | 1 | 1.7545 / 51.57 | element 3 |
| 6 | 6.613 | 2.3 | air |  |
| 7 | 19.627 | 2.2 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 46.479 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.299 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | 56.187 | 4.5 | air | asphere |
| 12 | 23.422 | 1.3 | 1.8335 / 21 | element 6 |
| 13 | 7.795 | 3.2 | 1.7725 / 49.77 | element 7 |
| 14 | 1772.61 | d14 | air | asphere |
| 15 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.6272E-04 | -7.3085E-07 | 2.1844E-07 | -7.2289E-09 | 1.8247E-10 |
| 11 | 0 | 5.1455E-05 | 2.8732E-06 | -2.1825E-07 | 6.9571E-09 | -7.7985E-11 |
| 14 | 0 | 2.2652E-04 | 3.2145E-06 | -8.3194E-07 | 7.6761E-08 | -1.9746E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | Embodiment 43 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 43 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.0268 | printed | Embodiment 43 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 11 is printed as 051455 x 10^-4, without its decimal point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
