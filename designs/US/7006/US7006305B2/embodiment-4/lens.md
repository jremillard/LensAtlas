# Camera lens, 3 elements, 4.65 mm, f/2.8

- lens: US7006305B2/embodiment-4
- source: US7006305B2
- example: Embodiment 4, numerical data 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 3 elements and 6 aspheric surfaces. The focal length is 4.65 mm
at f/2.8, with a half field of 33 degrees.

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
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.05 | 1.05 | 1.5256 / 56.4 | element 1, asphere |
| 2 | 5.69 | 0.45 | air | asphere |
| 3 | infinity | 0.64 | air | stop |
| 4 | -1.68 | 1.56 | 1.5256 / 56.4 | element 2, asphere |
| 5 | -1.12 | 0.1 | air | asphere |
| 6 | -34.06 | 1.88 | 1.5839 / 30.2 | element 3, asphere |
| 7 | 2.68 | 1.33 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.46507 | 3.7625E-04 | 8.1987E-04 |
| 2 | 3.5391 | 1.1185E-02 | 0 |
| 4 | 1.4236 | -4.7874E-02 | -3.4864E-02 |
| 5 | -0.60437 | 4.265E-02 | -1.0446E-02 |
| 6 | 226.22 | -1.104E-03 | 0 |
| 7 | -11.85 | -1.6923E-02 | 3.9551E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Embodiment 4, numerical data 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.33 | mm | 0.1 | printed | Embodiment 4, numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed with two digits after rounding; the table gives a slightly different
  value.
- The table prints one more row, a plane surface 8 with the distance 1.51. The light already comes
  together 1.35 mm behind surface 7, as the distance 1.33 of surface 7 says; the row is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
