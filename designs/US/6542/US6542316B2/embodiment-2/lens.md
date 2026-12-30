# Wide-angle projection lens, 11 elements, 8.3924 mm, f/3

- lens: US6542316B2/embodiment-2
- source: US6542316B2
- example: Embodiment 2 (tables 3 and 4) in text.md
- type: wide-angle projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.3924
- f_number: 3
- half_field_deg: 46.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle projection
lens and a projection-type image display device". It has 11 elements and 2 aspheric surfaces. The
focal length is 8.3924 mm at f/3, with a half field of 46.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 593.26 from surface 1.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 395.752 | 7.99 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 395.752 | 1.26 | air | asphere |
| 3 | 56.313 | 3.91 | 1.7859 / 44.2 | element 2 |
| 4 | 24.67 | 9.52 | air |  |
| 5 | 77.628 | 3 | 1.834 / 37.2 | element 3 |
| 6 | 23.242 | 10.96 | air |  |
| 7 | -47.16 | 2.5 | 1.7859 / 44.2 | element 4 |
| 8 | 102.51 | 1.26 | air |  |
| 9 | 43.166 | 2.07 | 1.84666 / 23.9 | element 5 |
| 10 | 28.163 | 15.22 | 1.59551 / 39.2 | element 6 |
| 11 | -52.032 | 57.69 | air |  |
| 12 | 46.581 | 3.44 | 1.84666 / 23.9 | element 7 |
| 13 | 8472.494 | 14.84 | air |  |
| 14 | infinity | 13.5 | air | stop |
| 15 | -18.55 | 1.27 | 1.84666 / 23.9 | element 8 |
| 16 | 29.726 | 6.3 | 1.48749 / 70.2 | element 9 |
| 17 | -19.768 | 0.56 | air |  |
| 18 | 56.493 | 5.99 | 1.48749 / 70.2 | element 10 |
| 19 | -27.815 | 0.79 | air |  |
| 20 | 106.63 | 4.27 | 1.6668 / 33.1 | element 11 |
| 21 | -71.518 | 11.61 | air |  |
| 22 | infinity | 23 | 1.51633 / 64.1 | plate |
| 23 | infinity | 2.75 | air |  |
| 24 | infinity | 3 | 1.51633 / 64.1 | plate |
| 25 | infinity | 0.04219659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.820765 | 6.9197E-06 | -2.90711E-09 | 1.4978E-12 | -1.91702E-16 |
| 2 | -0.800752 | 6.06743E-06 | -3.17459E-09 | 9.2434E-13 | -1.65747E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| conjugates | distance from the object (screen) to the image |  | 800 | mm | 0.5 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The image falls 0.04 mm behind the last surface, the display.
- The printed distance between the conjugate points, 800 mm, is the sum of all spaces.
- The two aspheric surfaces have the same radius, as in the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
