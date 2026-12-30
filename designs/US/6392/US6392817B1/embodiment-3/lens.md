# Zoom lens, 13 elements, 1 to 2.84 mm, f/2.88 to 2.91

- lens: US6392817B1/embodiment-3
- source: US6392817B1
- example: Numerical value embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.84
- f_number: 2.88 to 2.91
- half_field_deg: 28.4 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens and optical
apparatus using the same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 2.84
mm at f/2.88 to 2.91, with a half field of 28.4 to 10.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 28.4 | 0.13 | 1.19 | 0.5 | 0.81 | 0.3563357 |
| 2 | 1.78 | not given | not given | 0.72 | 0.6 | 0.35 | 0.95 | 0.3590425 |
| 3 | 2.84 | 2.91 | 10.8 | 1.11 | 0.2 | 0.39 | 0.91 | 0.3604327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.887 | 0.16 | 1.84666 / 23.9 | element 1 |
| 2 | 2.457 | 0.83 | 1.48749 / 70.2 | element 2 |
| 3 | -27.998 | 0.03 | air |  |
| 4 | 2.132 | 0.53 | 1.772499 / 49.6 | element 3 |
| 5 | 8.454 | d5 | air |  |
| 6 | 15.623 | 0.09 | 1.834807 / 42.7 | element 4 |
| 7 | 0.683 | 0.34 | air |  |
| 8 | -5.683 | 0.08 | 1.517417 / 52.4 | element 5 |
| 9 | 0.745 | 0.39 | 1.84666 / 23.9 | element 6 |
| 10 | 2.61 | d10 | air |  |
| 11 | 1.975 | 0.23 | 1.58313 / 59.4 | element 7 |
| 12 | -2.22 | 0.14 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -2.373 | 0.08 | 1.84666 / 23.9 | element 8 |
| 15 | 1.647 | 0.34 | 1.696797 / 55.5 | element 9 |
| 16 | -1.995 | 0.03 | air |  |
| 17 | 4.685 | 0.29 | 1.6935 / 53.2 | element 10, asphere |
| 18 | -2.134 | d18 | air |  |
| 19 | infinity | 0.19 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.2 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.12 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -14.2973 | -6.32396E-02 | 2.28644E-01 | -3.08094E+00 | 3.29424E+01 | -1.00656E+02 |
| 17 | -23.6804 | -7.72564E-03 | 1.0765E-02 | -8.96955E-03 | -1.55468E-01 | 4.21895E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical value embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.78 | mm | 0.00712 | printed | Numerical value embodiment 3 in text.md |
| f_3 | focal length | position 3 | 2.84 | mm | 0.0114 | printed | Numerical value embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.220 for the radius of surface 12. The minus sign is lost: with -2.220 all
  three focal lengths follow, the image stays in one place and the light is sharp over the whole
  field.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
