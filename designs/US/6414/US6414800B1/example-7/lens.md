# Zoom lens for video cameras, 13 elements, 1 to 7.82 mm, f/2.85 to 2.89

- lens: US6414800B1/example-7
- source: US6414800B1
- example: Numerical example 7, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.82
- f_number: 2.85 to 2.89
- half_field_deg: 29.95 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 1 aspheric surface. The focal
length is 1 to 7.82 mm at f/2.85 to 2.89, with a half field of 29.95 to 4.2 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 29.95 | 0.16 | 3.1 | 1.16 | 1.107205 |
| 2 | 4.25 | not given | not given | 2.36 | 0.9 | 0.44 | 1.836009 |
| 3 | 7.82 | 2.89 | 4.2 | 2.98 | 0.28 | 0.76 | 1.51898 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.53 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 3.841 | 1.07 | 1.48749 / 70.2 | element 2 |
| 3 | -65.252 | 0.03 | air |  |
| 4 | 3.556 | 0.62 | 1.696797 / 55.5 | element 3 |
| 5 | 12.12 | d5 | air |  |
| 6 | 7.945 | 0.14 | 1.804 / 46.6 | element 4 |
| 7 | 0.965 | 0.57 | air |  |
| 8 | -2.805 | 0.12 | 1.719995 / 50.2 | element 5 |
| 9 | 6.429 | 0.09 | air |  |
| 10 | 2.079 | 0.37 | 1.84666 / 23.8 | element 6 |
| 11 | -9.838 | 0.11 | 1.772499 / 49.6 | element 7 |
| 12 | 3.978 | d12 | air |  |
| 13 | infinity | 0.26 | air | stop |
| 14 | 2.598 | 0.34 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 20.69 | 0.17 | air |  |
| 16 | 4.831 | 0.12 | 1.84666 / 23.8 | element 9 |
| 17 | 2.936 | 0.05 | air |  |
| 18 | 8.228 | 0.26 | 1.48749 / 70.2 | element 10 |
| 19 | -4.98 | 0.48 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -6.96 | 0.26 | 1.603112 / 60.6 | element 11 |
| 22 | -2.757 | 0.03 | air |  |
| 23 | 2.583 | 0.5 | 1.48749 / 70.2 | element 12 |
| 24 | -2.508 | 0.1 | 1.84666 / 23.8 | element 13 |
| 25 | -8.122 | 0.81 | air |  |
| 26 | infinity | 0.69 | 1.51633 / 64.1 | glass block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -5.81119 | 2.51527E-02 | -2.52475E-03 | -1.63592E-02 | 1.77936E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0085 | printed | Numerical example 7, in text.md |
| f_2 | focal length | position 2 | 4.25 | mm | 0.0085 | printed | Numerical example 7, in text.md |
| f_3 | focal length | position 3 | 7.82 | mm | 0.0085 | printed | Numerical example 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- **Misprint corrected:** radius of surface 21 from -3.96 to -6.96. As printed, the focal lengths
  are 21 to 28 % too long and the image does not stay in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
