# Photographic lens, 4 elements, 33.91 mm, f/2.89

- lens: US5862000A/embodiment-6
- source: US5862000A
- example: Embodiment 6 in text.md
- type: photographic lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.91
- f_number: 2.89
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has
4 elements and 1 aspheric surface. The focal length is 33.91 mm at f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.88125 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7415 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 32.9156 | 1.2 | air |  |
| 3 | -28.906 | 1.1 | 1.6727 / 32.1 | element 2 |
| 4 | 14.0087 | 1.7625 | air |  |
| 5 | 20 | 2.5429 | 1.67003 / 47.25 | element 3 |
| 6 | -21 | 11.74 | air |  |
| 7 | -7.8046 | 1 | 1.52542 / 55.78 | element 4 |
| 8 | -10.8237 | 14.7104 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.4178E-05 | -9.8358E-07 | -1.6111E-09 | -8.4144E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.91 | mm | 0.136 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 14.7104 | mm | 0.20346 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text speaks of a field angle of about 64 degrees for these lenses, a half field of about 32
  degrees. No number is printed for this example.
- Stop: the text puts the aperture stop between the second and the third lens element. As a second
  possibility it names the space between the third and the fourth.
- The text prints the term A8 as "-1.6111 x 8^-9". Taken as -1.6111E-9.
- The table was read by an AI from the text of the patent and traced before it was taken.
