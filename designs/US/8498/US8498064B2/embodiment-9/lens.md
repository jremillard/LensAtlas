# Camera lens, 4 elements, 4.106 mm, f/2.4

- lens: US8498064B2/embodiment-9
- source: US8498064B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.106
- f_number: 2.4
- half_field_deg: 35.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements and 8 aspheric surfaces. The focal length is 4.106 mm at f/2.4, with a half field of 35.65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.835 | 0.763 | 1.535 / 56.3 | element 1, asphere |
| 3 | -5.223 | 0.03 | air | conic, asphere |
| 4 | -8.082 | 0.43 | 1.614 / 25.6 | element 2, asphere |
| 5 | 4.013 | 0.931 | air | asphere |
| 6 | -5.185 | 0.894 | 1.535 / 56.3 | element 3, conic, asphere |
| 7 | -1.849 | 0.1 | air | asphere |
| 8 | 1.599 | 0.65 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.772 | 0.382 | air | asphere |
| 10 | infinity | 0.1 | 1.518 / 64.1 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.2 | 0 | 2.12E-01 | 0 | -2.52E-01 | 0 | 2.21E-01 | 0 | -9.89E-02 | 0 |
| 3 | 9.49 | 0 | 5.13E-02 | 0 | -8.63E-02 | 0 | 9.51E-02 | 0 | -4.08E-02 | 0 |
| 4 | 0 | 1.75E-02 | 3.55E-02 | 9.14E-03 | -4.21E-02 | -3.26E-02 | 9.92E-02 | 1.62E-02 | -3.89E-02 | 0 |
| 5 | 1.36 | 1.03E-02 | 2.46E-02 | 2.86E-02 | -1.53E-02 | -9.77E-03 | 3.53E-02 | -2.75E-02 | 2.22E-02 | 0 |
| 6 | 1.94 | 3.7E-02 | 8.15E-02 | -1.33E-01 | 2.5E-02 | -1.62E-02 | 2.38E-02 | 5.09E-03 | -8.84E-03 | 0 |
| 7 | -0.177 | -2.28E-02 | -5.38E-02 | 1.7E-01 | -1.37E-01 | 3.47E-02 | -1.49E-02 | 1.49E-02 | 5.01E-03 | -4.28E-03 |
| 8 | -4.66 | -1.67E-01 | -2.15E-01 | 1.13E-01 | 1.44E-02 | 8.84E-03 | -4.1E-03 | -2.92E-03 | -9.4E-05 | 3.47E-04 |
| 9 | -3.21 | -1.05E-01 | -1.13E-01 | 1.27E-01 | -3.14E-02 | -5.24E-03 | 1.17E-03 | 9.1E-04 | -2.05E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.106 | mm | 0.0164 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the term of 5th order of surface 4 as -9.14E-03. Only +9.14E-03 gives a sharp
  picture (rms 3 to 9 micrometers over the field instead of 30 to 80), so the sign is taken as a
  misprint.
- The table of aspheric terms has columns from the 3rd to the 11th order. Surfaces 2 and 3 fill only
  the even ones, 4, 6, 8 and 10; the picture is sharp this way.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
