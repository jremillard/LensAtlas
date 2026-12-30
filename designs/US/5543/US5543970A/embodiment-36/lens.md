# Zoom lens, 10 elements, 7.2 to 54.4 mm, f/1.63 to 2.3

- lens: US5543970A/embodiment-36
- source: US5543970A
- example: Embodiment 36 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 54.4
- f_number: 1.63 to 2.3
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 7.2 to 54.4 mm at f/1.63 to 2.3, with a half
field of 30 degrees. The table gives 3 positions.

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
| 1 | 54.4 | 2.3 | not given | 27.996 | 1.5 | 9.8 | 6 | 5.691737 |
| 2 | 19 | 1.93 | not given | 14.652 | 14.844 | 6.23 | 9.57 | 5.691871 |
| 3 | 7.2 | 1.63 | 30 | 1 | 28.496 | 9.482 | 6.318 | 5.692298 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.945 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 31.646 | 4.6 | 1.58913 / 61.11 | element 2 |
| 3 | 309.521 | 0.1 | air |  |
| 4 | 30.107 | 3.4 | 1.691 / 54.75 | element 3 |
| 5 | 87.433 | d5 | air |  |
| 6 | 40 | 1 | 1.805 / 40.97 | element 4 |
| 7 | 10.237 | 3.5 | air |  |
| 8 | -34.725 | 1 | 1.7725 / 49.77 | element 5 |
| 9 | 12.48 | 1.4 | air |  |
| 10 | 15.679 | 2.7 | 1.80518 / 25.43 | element 6 |
| 11 | 477.432 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.035 | 4.5 | 1.60311 / 60.74 | element 7 |
| 14 | 131.887 | 0.1 | air |  |
| 15 | 12.897 | 3.2 | 1.67 / 57.07 | element 8 |
| 16 | 41.114 | 0.55 | air |  |
| 17 | 191.236 | 1.4 | 1.84666 / 23.82 | element 9 |
| 18 | 12.318 | 1.4 | air |  |
| 19 | 13.363 | 2.3 | 1.58913 / 61.11 | element 10 |
| 20 | 83.866 | d20 | air | asphere |
| 21 | infinity | 4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | 3.0928E-04 | 3.2936E-07 | 7.715E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 54.4 | mm | 0.218 | printed | Embodiment 36 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 36 in text.md |
| f_3 | focal length | position 3 | 7.2 | mm | 0.0288 | printed | Embodiment 36 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 60° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
