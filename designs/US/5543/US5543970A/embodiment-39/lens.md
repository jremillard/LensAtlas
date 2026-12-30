# Zoom lens, 9 elements, 6.68 to 50.4 mm, f/1.64 to 1.73

- lens: US5543970A/embodiment-39
- source: US5543970A
- example: Embodiment 39 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 50.4
- f_number: 1.64 to 1.73
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 6.68 to 50.4 mm at f/1.64 to 1.73, with a half field of
31.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50.4 | 1.73 | not given | 24.813 | 1.4 | 8 | 6 | 6.551688 |
| 2 | 17.1 | 1.95 | not given | 12.397 | 12.316 | 4.321 | 9.679 | 6.552277 |
| 3 | 6.68 | 1.64 | 31.5 | 1 | 24.213 | 7.695 | 6.305 | 6.551863 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.879 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 26.091 | 5.2 | 1.6968 / 56.47 | element 2 |
| 3 | 121.731 | 0.1 | air |  |
| 4 | 30.111 | 3.5 | 1.713 / 53.93 | element 3 |
| 5 | 79.916 | d5 | air |  |
| 6 | 65.945 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 8.218 | 3.5 | air |  |
| 8 | -33.994 | 0.9 | 1.7725 / 49.77 | element 5 |
| 9 | 17.177 | 1.4 | air |  |
| 10 | 17.32 | 2.6 | 1.80518 / 25.43 | element 6 |
| 11 | 319.125 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.639 | 5.5 | 1.618 / 63.39 | element 7, asphere |
| 14 | 146.367 | 1.2 | air |  |
| 15 | 65.452 | 1.2 | 1.8335 / 21 | element 8 |
| 16 | 14.265 | 1.7 | air |  |
| 17 | 11.056 | 3.5 | 1.60311 / 60.74 | element 9 |
| 18 | -163.248 | d18 | air | asphere |
| 19 | infinity | 4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -3.4219E-05 | -4.0465E-07 | 1.0207E-08 | -1.9276E-10 | 8.0767E-13 |
| 18 | 0 | 2.4218E-04 | 5.406E-06 | -2.0697E-07 | 5.3767E-09 | -4.1873E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | Embodiment 39 in text.md |
| f_2 | focal length | position 2 | 17.1 | mm | 0.0684 | printed | Embodiment 39 in text.md |
| f_3 | focal length | position 3 | 6.68 | mm | 0.0267 | printed | Embodiment 39 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 63° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
