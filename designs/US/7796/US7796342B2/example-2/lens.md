# Capsule endoscope objective, 4 elements, 1 mm, f/1.4

- lens: US7796342B2/example-2
- source: US7796342B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 85.4
- wavelength_um: 0.5876
- reading: AI

## Description

A capsule endoscope objective by Fujifilm Corporation from the patent "Imaging lens system and
capsule endoscope". It has 4 elements and four aspheric surfaces. The focal length is 1 mm at f/1.4,
with a half field of 85.4 degrees. It looks through the front cover of a capsule that is swallowed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.957 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.2579 | 1.4971 | 1.575 / 32.2 | front cover |
| 2 | 8.7517 | 5.8627 | air |  |
| 3 | 21.0846 | 1.1291 | 1.53039 / 55.2 | element 1, asphere |
| 4 | 1.2635 | 1.2642 | air | asphere |
| 5 | infinity | 0.3829 | air | stop |
| 6 | -21.3026 | 2.1301 | 1.804 / 46.6 | element 2 |
| 7 | -3.0244 | 0.1873 | air |  |
| 8 | 7.5453 | 1.4255 | 1.804 / 46.6 | element 3 |
| 9 | -7.1995 | 0.1865 | air |  |
| 10 | 2.6921 | 1.5813 | 1.53039 / 55.2 | element 4, asphere |
| 11 | -4.0858 | 0.1871 | air | asphere |
| 12 | infinity | 1.0199 | 1.5592 / 53.9 | cover glass |
| 13 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1806E-03 | 6.0847E-04 | 1.1648E-04 | 1.1526E-05 | -3.1849E-07 | -5.5674E-07 | -1.9003E-07 | -4.4059E-08 | -6.254E-09 | 3.8526E-10 | 6.0256E-10 | 1.8528E-10 | 1.0491E-11 | -3.7667E-12 | -6.3129E-13 | -1.3027E-13 | -2.5007E-15 | 3.8559E-15 |
| 4 | -1 | 3.0189E-02 | 2.9023E-02 | -1.1704E-03 | -1.145E-04 | 3.8652E-03 | 4.5996E-03 | 3.2054E-03 | 1.5331E-03 | 4.4516E-04 | -5.1892E-05 | -2.061E-04 | -2.1831E-04 | -1.9444E-04 | -3.3983E-05 | -2.3424E-07 | -1.2454E-07 | 0 | 3.9978E-20 |
| 10 | -1 | 6.2958E-03 | -6.049E-03 | 3.8647E-03 | 1.3835E-03 | 9.1107E-05 | -1.2677E-04 | -7.7351E-05 | -2.3361E-05 | -8.6265E-08 | 5.3226E-06 | 4.332E-06 | 2.3286E-06 | 8.4037E-07 | 3.8252E-08 | -2.8889E-07 | -3.6116E-07 | -1.7141E-08 | 0 |
| 11 | -1 | 4.0413E-02 | 1.1306E-02 | 2.8963E-03 | 1.6035E-03 | 9.461E-04 | 4.0676E-04 | 9.5714E-05 | -3.5343E-05 | -6.5696E-05 | -5.5364E-05 | -3.5172E-05 | -1.7641E-05 | -5.8258E-06 | 8.5904E-07 | 3.9596E-06 | 1.5778E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 3 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 16.957 mm | 0 | mm | 0.15 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the object as surface 1. It is a sphere with the radius 29.0057 mm. So surface 1
  here is surface 2 of the patent, and so on.
- The aspheric surfaces have odd terms too.
- The numbers are scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
