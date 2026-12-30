# Zoom lens, 12 elements, 1 to 5.98 mm, f/1.85 to 2.11

- lens: US5847882A/example-14
- source: US5847882A
- example: Example 14 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.98
- f_number: 1.85 to 2.11
- half_field_deg: 30.85 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 12 elements
and 1 aspheric surface. The focal length is 1 to 5.98 mm at f/1.85 to 2.11, with a half field of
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.2 | 2.35 | 0.29 | 0.86 | 0.5729866 |
| 2 | 3.84 | not given | not given | 1.79 | 0.76 | 0.78 | 0.37 | 0.5645399 |
| 3 | 5.98 | 2.11 | 5.7 | 2.24 | 0.3 | 0.61 | 0.54 | 0.5714416 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.858 | 0.28 | 1.846659 / 23.8 | element 1 |
| 2 | 3.628 | 1.26 | 1.603112 / 60.7 | element 2 |
| 3 | -478.413 | 0.04 | air |  |
| 4 | 2.985 | 0.73 | 1.603112 / 60.7 | element 3 |
| 5 | 7.503 | d5 | air |  |
| 6 | 7.219 | 0.12 | 1.806098 / 41 | element 4 |
| 7 | 0.994 | 0.44 | air |  |
| 8 | -2.897 | 0.12 | 1.806098 / 41 | element 5 |
| 9 | 2.028 | 0.21 | air |  |
| 10 | 2.279 | 0.44 | 1.846659 / 23.8 | element 6 |
| 11 | 36.548 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 2.069 | 0.73 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -1.988 | d14 | air |  |
| 15 | -4.254 | 0.2 | 1.806098 / 41 | element 8 |
| 16 | 2.642 | d16 | air |  |
| 17 | 3.39 | 0.49 | 1.51633 / 64.2 | element 9 |
| 18 | -2.961 | 0.04 | air |  |
| 19 | 2.046 | 0.15 | 1.846659 / 23.8 | element 10 |
| 20 | 1.158 | 0.61 | 1.48749 / 70.2 | element 11 |
| 21 | -6.436 | 0.49 | air |  |
| 22 | infinity | 1.05 | 1.51633 / 64.2 | face plate or filter, element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.659 | -4.121E-02 | -1.083E-02 | 1.125E-02 | -1.238E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00509 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 3.84 | mm | 0.0196 | printed | Example 14 in text.md |
| f_3 | focal length | position 3 | 5.98 | mm | 0.0304 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first two thicknesses are printed as 0.2286 and 0.26. The second print of this table (Example
  20) has 0.28 and 1.26, and only with these do the focal lengths follow.
- The patent prints this table a second time as Example 20, with some numbers different by
  misprints. The numbers here are those of Example 14.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00081 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
