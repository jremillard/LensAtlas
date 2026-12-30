# Zoom lens, 9 elements, 7.7 to 58.4 mm, f/1.63 to 2.3

- lens: US5543970A/embodiment-37
- source: US5543970A
- example: Embodiment 37 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 58.4
- f_number: 1.63 to 2.3
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and 1 aspheric surface. The focal length is 7.7 to 58.4 mm at f/1.63 to 2.3, with a half field of 28
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 58.4 | 2.3 | not given | 30.461 | 1.4 | 11 | 6 | 5.676138 |
| 2 | 21 | 1.93 | not given | 15.938 | 15.923 | 5.503 | 11.47 | 5.685032 |
| 3 | 7.7 | 1.63 | 28 | 1 | 30.861 | 9.104 | 7.896 | 5.675526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.581 | 1.3 | 1.84666 / 23.82 | element 1 |
| 2 | 20.325 | 1.5 | air |  |
| 3 | 21.922 | 5.7 | 1.713 / 53.93 | element 2 |
| 4 | -1067.213 | d4 | air |  |
| 5 | 42.31 | 0.9 | 1.805 / 40.97 | element 3 |
| 6 | 11.119 | 3 | air |  |
| 7 | -30.601 | 0.9 | 1.7725 / 49.77 | element 4 |
| 8 | 13.279 | 1.4 | air |  |
| 9 | 16.761 | 2.6 | 1.76182 / 26.55 | element 5 |
| 10 | -184.356 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.173 | 4.8 | 1.60311 / 60.74 | element 6 |
| 13 | 103.283 | 0.1 | air |  |
| 14 | 14.126 | 3.1 | 1.67 / 57.07 | element 7 |
| 15 | 32.754 | 0.7 | air |  |
| 16 | 131.179 | 1.3 | 1.84666 / 23.82 | element 8 |
| 17 | 13.177 | 1.4 | air |  |
| 18 | 13.414 | 2.4 | 1.60311 / 60.74 | element 9 |
| 19 | 104.28 | d19 | air | asphere |
| 20 | infinity | 4 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 2.7392E-04 | -6.6226E-07 | 7.0141E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 58.4 | mm | 0.234 | printed | Embodiment 37 in text.md |
| f_2 | focal length | position 2 | 21 | mm | 0.084 | printed | Embodiment 37 in text.md |
| f_3 | focal length | position 3 | 7.7 | mm | 0.0308 | printed | Embodiment 37 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 56° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0084 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
