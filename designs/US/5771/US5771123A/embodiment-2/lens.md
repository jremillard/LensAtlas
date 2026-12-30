# Zoom lens, embodiment 2

- lens: US5771123A/embodiment-2
- source: US5771123A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.11
- f_number: 1.85 to 2.53
- half_field_deg: 30.25 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 13 elements and 4 aspheric surfaces. The focal length is 1 to 12.11 mm at f/1.85 to 2.53,
with a half field of 30.25 to 2.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.25 | 0.19 | 3.61 | 1.13 | 0.21 | 0.9989231 |
| 2 | 5.15 | not given | not given | 2.92 | 0.89 | 0.63 | 0.71 | 0.9924221 |
| 3 | 12.11 | 2.53 | 2.75 | 3.69 | 0.12 | 1.13 | 0.21 | 0.9855693 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.036 | 0.18 | 1.84666 / 23.8 | element 1 |
| 2 | 4.937 | 1.07 | 1.696797 / 55.5 | element 2 |
| 3 | -19.999 | 0.04 | air |  |
| 4 | 4.32 | 0.64 | 1.834807 / 42.7 | element 3 |
| 5 | 11.146 | d5 | air |  |
| 6 | 11.105 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.228 | 0.52 | air |  |
| 8 | -1.547 | 0.12 | 1.658441 / 50.9 | element 5 |
| 9 | 1.804 | 0.45 | 1.846659 / 23.8 | element 6 |
| 10 | -10.12 | d10 | air |  |
| 11 | 2.412 | 0.49 | 1.48749 / 70.2 | element 7, asphere |
| 12 | -11.439 | 0.17 | air |  |
| 13 | infinity | 0.38 | air | stop |
| 14 | infinity | 0.19 | 1.523 / 58.6 | element 8 |
| 15 | infinity | 0.67 | 1.4165 / 52.2 | element 9 |
| 16 | infinity | 0.19 | 1.523 / 58.6 | element 10 |
| 17 | infinity | d17 | air |  |
| 18 | 1.575 | 0.12 | 1.84666 / 23.8 | element 11 |
| 19 | 0.936 | 0.79 | 1.6691 / 55.4 | element 12 |
| 20 | -8.267 | d20 | air | asphere |
| 21 | -4.13 | 0.14 | 1.6691 / 55.4 | element 13, asphere |
| 22 | 9.475 | 0.18 | air | asphere |
| 23 | infinity | 0.83 | 1.51633 / 64.2 | glass block |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -4.74807 | 2.77708E-02 | -1.14986E-02 | 3.39503E-03 | -1.84323E-04 |
| 20 | -440.703 | -3.04198E-02 | 7.08406E-02 | -6.14165E-02 | 0 |
| 21 | -121.682 | 2.78408E-01 | -1.44633E-01 | 0 | 0 |
| 22 | 108.476 | 4.49553E-01 | -2.5051E-01 | 6.58503E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.15 | mm | 0.0206 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 12.11 | mm | 0.0484 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. The three plane plates behind the
  stop are the variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The table prints the index 1.546660 with the Abbe number 23.8 for the lens at R18. The glass with
  23.8 has 1.846660 everywhere else in the patent, and with it the focal lengths come out as
  printed, so it is used.
- The table prints C = 1.14986e-02 for R11. With a minus sign the light at all positions meets
  within 0.012, with the printed sign only within 0.7, so the minus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
