# Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98

- lens: US5543970A/embodiment-31
- source: US5543970A
- example: Embodiment 31 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.85 to 1.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9.25 to 52.5 mm at f/1.85 to 1.98. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 1.98 | 36.975 | 1 | 15 | 5 | 13.02169 |
| 2 | 19 | 1.98 | 17.857 | 15.118 | 11.453 | 8.547 | 13.02277 |
| 3 | 9.25 | 1.85 | 1.1 | 26.875 | 13.198 | 6.802 | 13.02317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.393 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 23 | 1.4 | air |  |
| 3 | 24.437 | 5.2 | 1.713 / 53.93 | element 2 |
| 4 | 332.404 | d4 | air |  |
| 5 | -269.129 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.231 | 4 | air |  |
| 7 | 41.906 | 2.2 | 1.84666 / 23.82 | element 4 |
| 8 | -196.85 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 14.17 | 1.5 | 1.84666 / 23.82 | element 5, asphere |
| 11 | 8.975 | 7.3 | 1.67 / 57.07 | element 6 |
| 12 | -55.734 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -9.6729E-05 | -5.341E-07 | -7.8675E-09 |
| 10 | 0 | 1.1026E-05 | 6.3211E-08 | 2.1263E-09 |
| 12 | 0 | 8.5917E-05 | 6.3785E-08 | 8.3871E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Embodiment 31 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 31 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0064 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
