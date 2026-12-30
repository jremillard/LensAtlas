# Zoom lens, 7 elements, 9.25 to 52.5 mm, f/1.63 to 2.27

- lens: US5543970A/embodiment-2
- source: US5543970A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.63 to 2.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 9.25 to 52.5 mm at f/1.63 to 2.27. The table gives 3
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
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.27 | 27.968 | 2.9 | 6.1 | 5 | 8.510929 |
| 2 | 19 | 1.63 | 13.286 | 17.581 | 2.649 | 8.451 | 8.511075 |
| 3 | 9.25 | 1.63 | 1.999 | 28.869 | 5.348 | 5.752 | 8.510484 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.353 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 19.918 | 1.4 | air |  |
| 3 | 21.437 | 5.3 | 1.713 / 53.93 | element 2 |
| 4 | -403.794 | d4 | air |  |
| 5 | -39.216 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.429 | 2.1 | air | asphere |
| 7 | 14.087 | 3 | 1.84666 / 23.82 | element 4 |
| 8 | 29.122 | d8 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | 15.958 | 4.2 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -71.528 | 5.3 | air |  |
| 12 | -20.112 | 2.5 | 1.84666 / 23.82 | element 6 |
| 13 | 23.352 | 1.8 | air |  |
| 14 | 22.6 | 4.2 | 1.713 / 53.93 | element 7, asphere |
| 15 | -15.967 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.9345E-04 | -1.4283E-08 | -4.5281E-08 |
| 10 | 0 | -1.3108E-05 | -1.346E-07 | 2.51E-10 |
| 14 | 0 | -1.1599E-04 | 2.5408E-07 | 1.2845E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- ε of surface 10 is printed as 0.10000 x 10^-4, all others as 0.10000 x 10. With 1 the light meets
  a hundred times better, so 1 is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
