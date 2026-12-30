# Zoom lens, 8 elements, 20.3 to 58.8 mm, f/4.65 to 8.08

- lens: US5793532A/example-1
- source: US5793532A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 58.8
- f_number: 4.65 to 8.08
- half_field_deg: 40.85 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 20.3 to 58.8 mm at f/4.65 to 8.08, with a half field of 40.85
to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 4.65 | 40.85 | 4.6408 | 0.2 | 10.3131 | 4.972625 |
| 2 | 34.6 | 6 | 27.1 | 3.1266 | 0.8852 | 5.4827 | 19.65667 |
| 3 | 58.8 | 8.08 | 16.5 | 2.541 | 0.1907 | 2 | 45.5978 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.6501 | 1.32 | 1.6968 / 55.53 | element 1 |
| 2 | 13.5156 | d2 | air | asphere |
| 3 | 14.0724 | 5.3 | 1.59551 / 39.21 | element 2 |
| 4 | -65.5683 | 1.8 | air |  |
| 5 | -13.4892 | 3.799 | 1.8044 / 39.58 | element 3 |
| 6 | 100.9235 | 0.15 | air |  |
| 7 | 27.5226 | 3.3 | 1.48749 / 70.21 | element 4 |
| 8 | -15.2438 | d8 | air | asphere |
| 9 | 29.8777 | 5.7 | 1.54771 / 62.83 | element 5 |
| 10 | -7.3236 | 1.2 | 1.8061 / 40.95 | element 6 |
| 11 | -13.0724 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -24.275 | 2.94 | 1.60342 / 38.01 | element 7 |
| 14 | -11.9884 | 2.869 | air |  |
| 15 | -8.8133 | 1.8 | 1.72916 / 54.68 | element 8, asphere |
| 16 | -490 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.4433E-06 | -1.6121E-07 | 2.0065E-09 | -3.105E-11 |
| 8 | 0 | 4.215E-05 | 3.7338E-08 | -7.3452E-09 | -1.8628E-10 |
| 15 | 0 | 5.9905E-05 | 1.3502E-06 | -3.4295E-08 | 5.334E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 34.6 | mm | 0.138 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A10 of surface 15 as 0.53340 x 10^-8. It is read as 10^-9: only then is the image
  sharp over the whole wide field (blur 27 times smaller).
- The table was read by an AI from the text of the patent and traced before it was taken.
