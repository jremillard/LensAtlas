# Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98

- lens: US5543970A/embodiment-24
- source: US5543970A
- example: Embodiment 24 in text.md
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
| 1 | 52.5 | 1.98 | 33.891 | 1 | 11.5 | 5 | 17.49113 |
| 2 | 19 | 1.99 | 16.508 | 18.382 | 8.974 | 7.526 | 17.49128 |
| 3 | 9.25 | 1.85 | 2 | 32.891 | 11.062 | 5.438 | 17.49194 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.384 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 22.052 | 1.4 | air |  |
| 3 | 23.457 | 5.2 | 1.713 / 53.93 | element 2 |
| 4 | 237.229 | d4 | air |  |
| 5 | -147.614 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.584 | 3.7 | air |  |
| 7 | 46.268 | 2.2 | 1.84666 / 23.82 | element 4 |
| 8 | -129.592 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 27.508 | 7.5 | 1.618 / 63.39 | element 5, asphere |
| 11 | -10.714 | 1.5 | 1.84666 / 23.82 | element 6 |
| 12 | -16.956 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -9.3831E-05 | -4.7468E-07 | -1.0598E-08 |
| 10 | 0 | -5.2279E-05 | 1.0319E-07 | -4.9502E-09 |
| 12 | 0 | -4.9583E-06 | 6.9285E-10 | -1.799E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The longest focal length is printed as 2.5; the table gives 52.50, so the first digit is missing
  in the print.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
