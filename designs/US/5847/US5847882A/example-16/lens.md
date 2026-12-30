# Zoom lens, 11 elements, 1 to 6 mm, f/1.85 to 2.04

- lens: US5847882A/example-16
- source: US5847882A
- example: Example 16 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6
- f_number: 1.85 to 2.04
- half_field_deg: 30.85 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
and 2 aspheric surfaces. The focal length is 1 to 6 mm at f/1.85 to 2.04, with a half field of 30.85
to 5.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.2 | 2.35 | 0.31 | 1.14 | 0.5946708 |
| 2 | 3.76 | not given | not given | 1.79 | 0.76 | 0.81 | 0.64 | 0.5902073 |
| 3 | 6 | 2.04 | 5.7 | 2.24 | 0.3 | 0.63 | 0.82 | 0.5926966 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.215 | 0.28 | 1.846659 / 23.8 | element 1 |
| 2 | 3.9 | 1.42 | 1.603112 / 60.7 | element 2 |
| 3 | -111.124 | 0.04 | air |  |
| 4 | 2.879 | 0.84 | 1.603112 / 60.7 | element 3 |
| 5 | 6.193 | d5 | air |  |
| 6 | 5.998 | 0.12 | 1.806098 / 41 | element 4 |
| 7 | 0.991 | 0.46 | air |  |
| 8 | -2.633 | 0.12 | 1.806098 / 41 | element 5 |
| 9 | 2.041 | 0.21 | air |  |
| 10 | 2.343 | 0.44 | 1.846659 / 23.8 | element 6 |
| 11 | 42.205 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 2.27 | 0.73 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -1.862 | d14 | air |  |
| 15 | -6.532 | 0.2 | 1.806098 / 41 | element 8 |
| 16 | 2.829 | d16 | air |  |
| 17 | 1.873 | 0.15 | 1.846659 / 23.8 | element 9 |
| 18 | 1.085 | 0.85 | 1.583126 / 59.4 | element 10 |
| 19 | -2.044 | 0.49 | air | asphere |
| 20 | infinity | 1.05 | 1.51633 / 64.2 | face plate or filter, element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.654 | -5.235E-02 | -1.093E-02 | 1.205E-02 | -1.465E-02 |
| 19 | -0.5996 | 2.686E-02 | -6.032E-03 | -1.379E-02 | -1.86E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00652 | printed | Example 16 in text.md |
| f_2 | focal length | position 2 | 3.76 | mm | 0.0245 | printed | Example 16 in text.md |
| f_3 | focal length | position 3 | 6 | mm | 0.0391 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens glass (index 1.583126) is printed one line too low, behind surface 19. It belongs
  behind surface 18.
- The patent prints this table a second time as Example 22, with some numbers different by
  misprints. The numbers here are those of Example 16.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00082 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
