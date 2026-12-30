# Zoom projection lens, 4 elements, 21.1367 to 23.1736 mm, f/2.64 to 2.76

- lens: US8520315B2/example-2
- source: US8520315B2
- example: Example 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.1367 to 23.1736
- f_number: 2.64 to 2.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Asia Optical from the patent "Zoom projection lens". It has 4 elements
with 4 aspheric surfaces. The focal length is 21.1367 to 23.1736 mm at f/2.64 to 2.76. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 |
|---|---|---|---|---|---|
| 1 | 21.1367 | 2.64 | not given | 22.17632 | 25.544 |
| 2 | 22.1754 | 2.7 | not given | 19.713044 | 26.215 |
| 3 | 23.1736 | 2.76 | not given | 17.553881 | 26.861 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.69428 | 4.595745 | 1.52467 / 56.40 | asphere |
| 2 | 7.444151 | d2 | air | asphere |
| 3 | 25.42443 | 4.37612 | 1.772499 / 49.60 |  |
| 4 | -163.263 | 13.2237 | air |  |
| 5 | -14.1112 | 0.652145 | 1.84663 / 23.59 | stop |
| 6 | 104.4594 | 0.807832 | air | asphere |
| 7 | 136.4019 | 5.641069 | 1.788001 / 47.39 |  |
| 8 | -11.057 | d8 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.27771 | -7.47E-05 | -2.29E-07 | 2.6E-09 | -5.71E-12 | -2.02E-14 | 1.19E-16 | -1.62E-19 |
| 2 | -0.75648 | -1.8E-04 | -7.48E-07 | 5.02E-09 | 4.42E-11 | -8.83E-13 | 4.79E-15 | -9.41E-18 |
| 5 | 1.123433 | -1.1E-04 | -1.22E-06 | -5.44E-08 | 4.79E-09 | -1.5E-10 | 0 | 0 |
| 6 | 28.72098 | 3.21E-05 | -5.91E-07 | 2.04E-08 | -2.43E-10 | -6.5E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.1367 | mm | 0.254 | printed | Table 4 |
| f_2 | focal length | position 2 | 22.1754 | mm | 0.266 | printed | Table 4 |
| f_3 | focal length | position 3 | 23.1736 | mm | 0.278 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop between the second and the third lens, without a distance.
  It is taken at the front surface of the third lens; with it the traced picture is sharp at every
  position.
- The patent prints 21 from the last lens to the display, the same for all positions; it is not told
  whether a cover glass belongs to it. The display distances here are the calculated paraxial image
  distances in air; only there is the picture sharp.
- The calculated focal lengths of the second and third position are 0.4 % and 1.1 % longer than
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
