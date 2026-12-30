# Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.73

- lens: US5543970A/embodiment-35
- source: US5543970A
- example: Embodiment 35 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 50.4
- f_number: 1.63 to 1.73
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 6.68 to 50.4 mm at f/1.63 to 1.73, with a half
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
| 1 | 50.4 | 1.73 | not given | 27.544 | 1.5 | 8.4 | 6 | 5.049445 |
| 2 | 17 | 1.88 | not given | 14.387 | 14.657 | 6.058 | 8.342 | 5.050314 |
| 3 | 6.68 | 1.63 | 31.5 | 1 | 28.044 | 8.732 | 5.668 | 5.050269 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.241 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 32.362 | 5.1 | 1.691 / 54.75 | element 2 |
| 3 | 249.03 | 0.1 | air |  |
| 4 | 30.28 | 3.4 | 1.691 / 54.75 | element 3 |
| 5 | 76.719 | d5 | air |  |
| 6 | 45.455 | 1 | 1.805 / 40.97 | element 4 |
| 7 | 10.307 | 3.7 | air |  |
| 8 | -40.204 | 1 | 1.7725 / 49.77 | element 5 |
| 9 | 12.369 | 1.4 | air |  |
| 10 | 15.377 | 2.8 | 1.80518 / 25.43 | element 6 |
| 11 | 211.329 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 12.687 | 4.2 | 1.60311 / 60.74 | element 7 |
| 14 | 125.22 | 0.1 | air |  |
| 15 | 12.581 | 3.2 | 1.67 / 57.07 | element 8 |
| 16 | 41.848 | 0.55 | air |  |
| 17 | 209.814 | 1.4 | 1.84666 / 23.82 | element 9 |
| 18 | 12.187 | 1.3 | air |  |
| 19 | 13.275 | 2.2 | 1.58913 / 61.11 | element 10 |
| 20 | 163.36 | d20 | air | asphere |
| 21 | infinity | 4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | 3.3194E-04 | 1.4137E-06 | 6.3625E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | Embodiment 35 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 35 in text.md |
| f_3 | focal length | position 3 | 6.68 | mm | 0.0267 | printed | Embodiment 35 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 63° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
