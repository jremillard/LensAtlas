# Zoom lens, 2 elements, 2.8 mm, f/2.83

- lens: US6181477B1/embodiment-5
- source: US6181477B1
- example: Embodiment 5, tables 13 to 15 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.83
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Imaging lens". It has 2 elements and 4 aspheric
surfaces. The focal length is 2.8 mm at f/2.83, with a half field of 28.6 degrees. The table gives 1
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 |
|---|---|---|---|---|
| 1 | 2.8 | 2.83 | 28.6 | 0.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.014 | 0.7 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 6.875 | 0.26 | air | asphere |
| 3 | infinity | 0.18 | air | stop |
| 4 | -1.644 | 1.07 | 1.58913 / 61.2 | element 2, asphere |
| 5 | -1.05 | 0.63 | air | asphere |
| 6 | infinity | 2.34 | 1.5168 / 64.2 | plane plate (filter) |
| 7 | infinity | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.6977E-02 | -4.30707E-02 | 7.51205E-02 | -4.0747E-02 |
| 2 | 0 | 1.41687E-01 | -2.10835E-01 | 5.29713E-01 | -7.50323E-01 |
| 4 | 0 | -2.46256E-01 | 9.27029E-01 | -6.41748E+00 | 1.07157E+01 |
| 5 | 0 | 2.98176E-02 | -6.02561E-02 | 3.7781E-01 | -4.94721E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.8 | mm | 0.0139 | printed | Embodiment 5, tables 13 to 15 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.72 | mm | 0.0168 | printed | Embodiment 5, tables 13 to 15 in text.md |
| f_2 | focal length of the second lens, surfaces 4 and 5 |  | 2.94 | mm | 0.0145 | printed | printed ratio f2/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 2 is printed as 5.875 and taken as 6.875. Then the ratio of the focal
  lengths |f1/f| is 3.8 (printed 3.8; with the printed radius 4.8), the focal length is 2.81 instead
  of 2.88 (printed 2.80), and the image lies 0.728 behind the glass plate (printed 0.72) instead of
  0.865.
- A10 of surface 2 is printed as "-7.50323E-D1" and read as -7.50323E-01.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00073 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
