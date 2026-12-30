# Zoom lens, 11 elements, 1 to 20 mm, f/1.89 to 3.18

- lens: US6751028B1/example-5
- source: US6751028B1
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20
- f_number: 1.89 to 3.18
- half_field_deg: 28.75 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to 20 mm at f/1.89 to 3.18,
with a half field of 28.75 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.89 | 28.75 | 0.17 | 7.07 | 2.51 | 1.22 | 1.317221 |
| 2 | 7.34 | not given | not given | 5.43 | 1.81 | 1.24 | 2.5 | 1.316835 |
| 3 | 20 | 3.18 | 1.55 | 6.91 | 0.33 | 2.95 | 0.78 | 1.336703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.233 | 0.34 | 1.84666 / 23.8 | element 1 |
| 2 | 7.17 | 1.27 | 1.603112 / 60.6 | element 2 |
| 3 | -105.995 | 0.05 | air |  |
| 4 | 6.33 | 0.68 | 1.696797 / 55.5 | element 3 |
| 5 | 14.095 | d5 | air |  |
| 6 | 7.072 | 0.2 | 1.834807 / 42.7 | element 4 |
| 7 | 1.465 | 0.8 | air |  |
| 8 | -30.695 | 0.17 | 1.834 / 37.2 | element 5 |
| 9 | 6.535 | 0.07 | air |  |
| 10 | 2.273 | 0.68 | 1.84666 / 23.8 | element 6, asphere |
| 11 | -20.04 | 0.06 | air |  |
| 12 | -6.212 | 0.17 | 1.882997 / 40.8 | element 7 |
| 13 | 4.029 | d13 | air |  |
| 14 | infinity | 0.24 | air | stop |
| 15 | 7.266 | 0.42 | 1.58913 / 61.1 | element 8, asphere |
| 16 | -6.822 | d16 | air | asphere |
| 17 | 3.832 | 0.2 | 1.805181 / 25.4 | element 9 |
| 18 | 1.708 | 0.73 | 1.622992 / 58.2 | element 10 |
| 19 | -5.692 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.2 | filter or cover glass, element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0.170649 | 6.917E-05 | 3.75749E-04 | -1.12207E-03 | 3.9987E-04 | 3.5913E-04 |
| 15 | -2.43481 | -1.30559E-02 | -1.05458E-03 | -4.16775E-03 | -1.2287E-03 | 0 |
| 16 | 0.253727 | -8.97451E-03 | -1.43273E-03 | -3.76794E-03 | -9.23858E-04 | 2.32567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 7.34 | mm | 0.0294 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients of the third aspheric surface are printed for surface 20, which is flat. They
  belong to surface 16, which carries the mark in the table; rays confirm it.
- The coefficient E of surface 15 is printed as -1.22870e-05. It is taken as -1.22870e-03: only so
  is the picture sharp at the short focal length (all light from the middle within 0.001 instead of
  0.059, on a focal length of 1).
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
