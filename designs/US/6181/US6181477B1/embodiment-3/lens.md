# Zoom lens, 2 elements, 2.5 mm, f/2.45

- lens: US6181477B1/embodiment-3
- source: US6181477B1
- example: Embodiment 3, tables 7 to 9 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.45
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Imaging lens". It has 2 elements and 4 aspheric
surfaces. The focal length is 2.5 mm at f/2.45, with a half field of 31.4 degrees. The table gives 1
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
| 1 | 2.5 | 2.45 | 31.4 | 0.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.14 | 0.7 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 4.722 | 0.33 | air | asphere |
| 3 | infinity | 0.46 | air | stop |
| 4 | -2.695 | 1.08 | 1.713 / 53.8 | element 2, asphere |
| 5 | -1.2 | 0.62 | air | asphere |
| 6 | infinity | 2.34 | 1.5168 / 64.2 | plane plate (filter) |
| 7 | infinity | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.52011E-02 | -3.3857E-02 | 3.29758E-02 | -6.429E-03 |
| 2 | 0 | 2.00909E-01 | -1.69322E-01 | 4.45012E-01 | -1.50427E-01 |
| 4 | 0 | -1.27562E-01 | 3.18856E-01 | -2.00083E+00 | 2.86738E+00 |
| 5 | 0 | 1.32522E-02 | 3.73996E-02 | -7.65258E-02 | 5.76368E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5 | mm | 0.0145 | printed | Embodiment 3, tables 7 to 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.73 | mm | 0.015 | printed | Embodiment 3, tables 7 to 9 in text.md |
| f_2 | focal length of the second lens, surfaces 4 and 5 |  | 2.325 | mm | 0.0134 | printed | printed ratio f2/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface lies 0.73 behind the last plane in the print; the table gives the focus 0.739
  behind it.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00099 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
