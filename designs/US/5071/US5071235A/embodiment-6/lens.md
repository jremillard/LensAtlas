# Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 8

- lens: US5071235A/embodiment-6
- source: US5071235A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6 to 8
- half_field_deg: 28.4 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Small type variable focal length lens". It has 4
elements and 2 aspheric surfaces. The focal length is 40 to 60 mm at f/5.6 to 8, with a half field
of 28.4 to 19.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.25 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 21 | 9.234711 |
| 2 | 60 | 8 | 19.8 | 10.79 | 33.6402 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.319 | 2.5 | 1.7725 / 49.6 | element 1 |
| 2 | 38.664 | 1.6 | air |  |
| 3 | -39.986 | 1.5 | 1.587 / 30 | element 2, asphere |
| 4 | 25.689 | 5 | air |  |
| 5 | 49.128 | 2 | 1.492 / 57 | element 3 |
| 6 | -15.168 | d6 | air | asphere |
| 7 | -21.072 | 1.5 | 1.51633 / 64.1 | element 4 |
| 8 | 400 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 2.175 | -3.1099E-05 | -4.59059E-07 |
| 6 | -8.43173 | -2.63761E-04 | 2.202E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies in this space
- The term A_2 of surface 6 is printed as 2.20200 x 10^-5. With it the edge of the beam misses the
  focus by 18 mm or more; with 2.202 x 10^-6 it stays within 0.4 mm like in the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
