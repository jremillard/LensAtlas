# Endoscope objective, 5 elements, 1 to 0.977 mm, f/8.2 to 12

- lens: US12153204B2/example-1
- source: US12153204B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.977
- f_number: 8.2 to 12
- half_field_deg: 66.3 to 66.7
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 5 elements and two aspheric surfaces. The focal length is 1 to 0.977 mm at f/8.2
to 12, with a half field of 66.3 to 66.7 degrees. A lens group inside moves to focus from far to
near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d10 |
|---|---|---|---|---|---|---|
| 1 | 1 | 8.2 | 66.3 | 13.262 | 0.62 | 0.409 |
| 2 | 0.977 | 12 | 66.7 | 3.316 | 0.401 | 0.628 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.142 | 0.357 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 0.845 | 0.63 | air | asphere |
| 3 | -22.588 | 2.542 | 1.89286 / 20.4 | element 2 |
| 4 | -4.064 | 0 | air |  |
| 5 | infinity | 0.138 | air | stop |
| 6 | -3.946 | 0.954 | 1.618 / 63.3 | element 3 |
| 7 | -1.558 | d7 | air |  |
| 8 | -26.081 | 0.99 | 1.59522 / 67.7 | element 4 |
| 9 | -1.135 | 0.408 | 1.89286 / 20.4 | element 5 |
| 10 | -1.957 | d10 | air |  |
| 11 | infinity | 3.265 | 1.5592 / 53.9 | plane plate |
| 12 | infinity | 0.306 | 1.51633 / 64.1 | plane plate |
| 13 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0155127E-01 | -3.7152932E-02 | 2.6922216E-03 | 8.8580013E-04 |
| 2 | 0 | -1.7185666E-01 | 7.8355761E-01 | -3.6399038E-01 | -5.1535956E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 0.977 | mm | 0.004 | printed | Table 2 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.05 | mm | 0.015 | printed | Table 1 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.05 | mm | 0.015 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first position is focused on the farthest point, the second on the nearest point.
- Half image height as printed: 1.398 mm.
- The patent uses the surface formula with KA in the place of 1 plus the usual conic constant. KA is
  1 for all surfaces, so the usual constant is 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
