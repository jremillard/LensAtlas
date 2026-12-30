# Endoscope objective, 10 elements, 0.75025 mm, f/3.6905

- lens: US12066603B2/example-8
- source: US12066603B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.75025 to 0.726
- f_number: 3.6905 to 3.6648
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 10
elements and three aspheric surfaces. The focal length is 0.75025 mm at f/3.6905. The second lens
unit moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.812.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 0.75025 | 3.6905 | 16 | 0.42707 | 1.05 |
| 2 | 0.726 | 3.6648 | 2.5 | 1.09071 | 0.38636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.9612 | 0.6709 | air | asphere |
| 3 | infinity | 0.4 | 1.494 / 75.01 | plate |
| 4 | infinity | 0.15 | air |  |
| 5 | -5.5346 | 0.25 | 1.7725 / 49.6 | element 2 |
| 6 | 2.402 | 0.45 | 1.95906 / 17.47 | element 3 |
| 7 | -15.4746 | d7 | air |  |
| 8 | 8.6565 | 0.5 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 51.2636 | d9 | air | asphere |
| 10 | 2.9556 | 0.4161 | 1.6516 / 58.55 | element 5 |
| 11 | -8.3048 | 0.1 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | -1.5648 | 0.25 | 1.883 / 40.76 | element 6 |
| 14 | 2.2526 | 0.4 | 1.497 / 81.54 | element 7 |
| 15 | -1.531 | 0.2 | air |  |
| 16 | -37.174 | 0.7 | 1.497 / 81.54 | element 8 |
| 17 | -1.218 | 0.336 | 1.7725 / 49.6 | element 9 |
| 18 | -1.9323 | 0.2 | air |  |
| 19 | 6.2625 | 0.5 | 1.497 / 81.54 | element 10 |
| 20 | -3.2562 | 0.65 | air |  |
| 21 | infinity | 0.2 | 1.51633 / 64.14 | plate |
| 22 | infinity | 0.203 | air |  |
| 23 | infinity | 4.3 | 1.63854 / 55.38 | plate |
| 24 | infinity | 0.35 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.0444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.416 | -8.465E-02 | 1.3557E-01 | -1.2736E-01 | 3.976E-02 | -1.2666E-09 |
| 8 | 0 | -4.4332E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -6.7341E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.75025 | mm | 0.003 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.726 | mm | 0.0029 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.044343 |  | 0.00022 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.21265 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.3 micrometers in the far
  setting and 3.2 in the near one.
- Field: the patent prints an image height of 0.812 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
