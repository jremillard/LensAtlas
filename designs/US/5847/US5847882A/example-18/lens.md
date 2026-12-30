# Zoom lens, 11 elements, 1 to 5.97 mm, f/1.85 to 2.13

- lens: US5847882A/example-18
- source: US5847882A
- example: Example 18 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.97
- f_number: 1.85 to 2.13
- half_field_deg: 30.85 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
and 2 aspheric surfaces. The focal length is 1 to 5.97 mm at f/1.85 to 2.13, with a half field of
30.85 to 5.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.2 | 2.34 | 0.29 | 1.06 | 0.512112 |
| 2 | 3.71 | not given | not given | 1.79 | 0.75 | 0.86 | 0.49 | 0.5098853 |
| 3 | 5.97 | 2.13 | 5.7 | 2.23 | 0.3 | 0.76 | 0.59 | 0.5128264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.454 | 0.28 | 1.846659 / 23.8 | element 1 |
| 2 | 4.213 | 2.16 | 1.603112 / 60.7 | element 2 |
| 3 | 273.515 | 0.04 | air |  |
| 4 | 2.979 | 1.01 | 1.603112 / 60.7 | element 3 |
| 5 | 6.298 | d5 | air |  |
| 6 | 5.324 | 0.12 | 1.772499 / 49.6 | element 4 |
| 7 | 0.927 | 0.46 | air |  |
| 8 | -2.452 | 0.12 | 1.806098 / 41 | element 5 |
| 9 | 2.041 | 0.21 | air |  |
| 10 | 2.255 | 0.44 | 1.846659 / 23.8 | element 6 |
| 11 | 33.368 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 2.269 | 0.73 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -1.858 | d14 | air |  |
| 15 | -7.346 | 0.2 | 1.846659 / 23.8 | element 8 |
| 16 | 3.047 | d16 | air |  |
| 17 | 1.894 | 0.15 | 1.846659 / 23.8 | element 9 |
| 18 | 1.273 | 0.02 | air |  |
| 19 | 1.353 | 0.85 | 1.583126 / 59.4 | element 10 |
| 20 | -1.99 | 0.49 | air | asphere |
| 21 | infinity | 1.05 | 1.51633 / 64.2 | face plate or filter, element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.654 | -5.606E-02 | -1.108E-02 | 1.205E-02 | -1.465E-02 |
| 20 | -0.5997 | 3.118E-02 | -5.914E-03 | -1.378E-02 | -1.86E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0092 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 3.71 | mm | 0.0341 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 5.97 | mm | 0.0549 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 19 is printed as -1.353. It is taken as 1.353, as in Example 19: only so do the focal
  lengths follow.
- The index of the last plate is printed one line too high, behind surface 20. It belongs behind
  surface 21.
- The patent prints this table a second time as Example 24, with some numbers different by
  misprints. The numbers here are those of Example 18.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00074 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
