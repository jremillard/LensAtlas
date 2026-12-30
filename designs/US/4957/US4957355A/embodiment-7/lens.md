# Camera lens, 11 elements, 18.435 mm, f/3.52

- lens: US4957355A/embodiment-7
- source: US4957355A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.435
- f_number: 3.52
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 11 elements and 1
aspheric surface. The focal length is 18.435 mm at f/3.52, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.376 | 1.6 | 1.79668 / 45.4 | element 1 |
| 2 | 23.866 | 4.3 | air |  |
| 3 | 30.826 | 7.2 | 1.6516 / 58.5 | element 2 |
| 4 | 149.984 | 0.1 | air |  |
| 5 | 18.801 | 1 | 1.79668 / 45.4 | element 3 |
| 6 | 10.219 | 4.7 | air |  |
| 7 | 28.207 | 1 | 1.62041 / 60.1 | element 4 |
| 8 | 12.302 | 2.5 | air |  |
| 9 | 105.563 | 1.2 | 1.62041 / 60.1 | element 5 |
| 10 | 19.563 | 11.8 | 1.69911 / 27.8 | element 6 |
| 11 | -22.773 | 2 | air |  |
| 12 | -23.365 | 4.5 | 1.64831 / 33.7 | element 7 |
| 13 | -17.244 | 1.2 | 1.86074 / 23 | element 8 |
| 14 | 90.144 | 0.4 | air |  |
| 15 | 96.165 | 3 | 1.66755 / 42 | element 9 |
| 16 | -19.675 | 3.467 | air |  |
| 17 | -58.405 | 5.2 | 1.59319 / 67.9 | element 10, asphere |
| 18 | -11.825 | 1.4 | 1.86074 / 23 | element 11 |
| 19 | -14.529 | 37.958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -4.541E-05 | -1.53E-07 | 2.059E-09 | -1.569E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.435 | mm | 0.0737 | printed | Embodiment 7 in text.md |
| bf | paraxial focus from the last surface |  | 37.958 | mm | 0.11061 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The text also prints the spaces for the nearest object.
- The text prints k = 1.0 for the asphere. By its equation this is a sphere as the base (conic
  constant 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
