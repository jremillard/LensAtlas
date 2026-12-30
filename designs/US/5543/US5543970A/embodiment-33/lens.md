# Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.79

- lens: US5543970A/embodiment-33
- source: US5543970A
- example: Embodiment 33 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 50.4
- f_number: 1.63 to 1.79
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 6.68 to 50.4 mm at f/1.63 to 1.79, with a half
field of 31.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50.4 | 1.79 | not given | 26.305 | 1.5 | 8.4 | 6 | 5.745091 |
| 2 | 17 | 1.9 | not given | 13.663 | 14.141 | 5.911 | 8.489 | 5.746047 |
| 3 | 6.68 | 1.63 | 31.5 | 1 | 26.804 | 8.912 | 5.488 | 5.745827 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.524 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 31.056 | 5.1 | 1.691 / 54.75 | element 2 |
| 3 | 310.019 | 0.1 | air |  |
| 4 | 30.78 | 3.3 | 1.691 / 54.75 | element 3 |
| 5 | 88.42 | d5 | air |  |
| 6 | 83.333 | 1 | 1.7725 / 49.77 | element 4 |
| 7 | 9.987 | 3.5 | air |  |
| 8 | -26.407 | 1 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 13.369 | 1.4 | air |  |
| 10 | 17.739 | 2.8 | 1.7552 / 27.51 | element 6 |
| 11 | -70.547 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 12.225 | 4.6 | 1.5168 / 64.2 | element 7 |
| 14 | 209.288 | 0.1 | air |  |
| 15 | 11.54 | 3.4 | 1.6425 / 58.04 | element 8 |
| 16 | 46.266 | 0.5 | air |  |
| 17 | 349.577 | 1.4 | 1.84666 / 23.82 | element 9 |
| 18 | 12.972 | 1.4 | air |  |
| 19 | 14.063 | 2.1 | 1.5168 / 64.2 | element 10 |
| 20 | 226.83 | d20 | air | asphere |
| 21 | infinity | 4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.4769E-05 | -1.0813E-06 | 6.9175E-09 |
| 20 | 0 | 4.5629E-04 | -8.0132E-07 | 1.4697E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | Embodiment 33 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 33 in text.md |
| f_3 | focal length | position 3 | 6.68 | mm | 0.0267 | printed | Embodiment 33 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 5 is printed as 8.420; with 88.420 all three focal lengths follow within
  0.01 % and the image stays in place.
- The full field of 63° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
