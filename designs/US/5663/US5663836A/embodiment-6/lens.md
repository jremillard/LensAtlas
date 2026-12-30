# Zoom lens, 5 elements, 28 to 80 mm, f/5 to 9.05

- lens: US5663836A/embodiment-6
- source: US5663836A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 80
- f_number: 5 to 9.05
- half_field_deg: 37.65 to 15.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 3 aspheric surfaces. The focal length is 28 to 80 mm at f/5 to
9.05, with a half field of 37.65 to 15.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 28 | 5 | 37.65 | 36.49 | 40.1 |
| 2 | 47.3 | 6.5 | 24.545 | 14.605 | 54.7 |
| 3 | 80 | 9.05 | 15.11 | 1.627 | 79.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.541 | 2 | 1.72 / 43.7 | element 1 |
| 2 | 15.693 | 6.8 | air | asphere |
| 3 | 26.856 | 3.5 | 1.80518 / 25.43 | element 2 |
| 4 | 57.289 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 10.753 | 9.99 | 1.497 / 81.61 | element 3, asphere |
| 7 | -23.77 | 2 | 1.7495 / 35.27 | element 4 |
| 8 | -112.91 | 1.09 | air |  |
| 9 | -44.614 | 2 | 1.717 / 47.94 | element 5, asphere |
| 10 | 104.313 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3383 | -7.1044E-06 | 5.2999E-09 | -1.4357E-10 | 0 |
| 6 | 0.2229 | -2.3436E-05 | -9.088E-08 | -1.2618E-09 | -1.3681E-12 |
| 9 | 0.6353 | -1.7152E-04 | -1.0439E-06 | -3.9303E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.1 | mm | 0.06 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 47.3 | mm | 0.189 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.7 | mm | 0.06 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 79.4 | mm | 0.06 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0035 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
