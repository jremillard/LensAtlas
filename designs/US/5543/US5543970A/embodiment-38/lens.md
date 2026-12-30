# Zoom lens, 9 elements, 6.68 to 50.4 mm, f/1.64 to 1.67

- lens: US5543970A/embodiment-38
- source: US5543970A
- example: Embodiment 38 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 50.4
- f_number: 1.64 to 1.67
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 6.68 to 50.4 mm at f/1.64 to 1.67, with a half field of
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
| 1 | 50.4 | 1.67 | not given | 24.856 | 1.4 | 7 | 6 | 5.739321 |
| 2 | 17 | 1.91 | not given | 12.872 | 13.384 | 3.95 | 9.05 | 5.734878 |
| 3 | 6.68 | 1.64 | 31.5 | 1 | 25.257 | 6.835 | 6.165 | 5.734751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.45 | 1.3 | 1.84666 / 23.82 | element 1 |
| 2 | 28.316 | 5.7 | 1.6968 / 56.47 | element 2 |
| 3 | 168.43 | 0.1 | air |  |
| 4 | 30.094 | 3.7 | 1.72 / 50.31 | element 3 |
| 5 | 87.126 | d5 | air |  |
| 6 | 79.486 | 0.9 | 1.7545 / 51.57 | element 4 |
| 7 | 8.574 | 4.1 | air |  |
| 8 | -97.831 | 0.9 | 1.6968 / 56.47 | element 5 |
| 9 | 15.963 | 1.4 | air |  |
| 10 | 14.603 | 2.7 | 1.7985 / 22.6 | element 6 |
| 11 | 34.308 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.318 | 5.5 | 1.618 / 63.39 | element 7, asphere |
| 14 | 334.622 | 1.2 | air |  |
| 15 | 82.198 | 1.2 | 1.8335 / 21 | element 8 |
| 16 | 14.841 | 1.7 | air |  |
| 17 | 11.22 | 3.5 | 1.60311 / 60.74 | element 9 |
| 18 | -291.531 | d18 | air | asphere |
| 19 | infinity | 4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -4.408E-05 | -4.2786E-07 | 8.3096E-09 | -1.7642E-10 | 5.894E-13 |
| 18 | 0 | 2.5983E-04 | 5.6984E-06 | -2.0856E-07 | 5.5977E-09 | -3.7559E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | Embodiment 38 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 38 in text.md |
| f_3 | focal length | position 3 | 6.68 | mm | 0.0267 | printed | Embodiment 38 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 63° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
