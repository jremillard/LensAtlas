# Miniature camera lens, 3 elements

- lens: US8345359B1/example-2
- source: US8345359B1
- example: Second specification, tables 3 and 4, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Hon Hai from the patent "Lens system". It has 3 elements, all with
aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.903 | 0.57 | 1.56 / 40 | element 1, asphere |
| 2 | 3.617 | 0.254 | air | asphere |
| 3 | infinity | 0.165 | air | stop |
| 4 | -3.437 | 1.247 | 1.54 / 58 | element 2, asphere |
| 5 | -0.588 | 0.05 | air | asphere |
| 6 | 2.07 | 0.433 | 1.58 / 32 | element 3, asphere |
| 7 | 0.638 | 0.635 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.167 | cover glass |
| 9 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.7236 | 9.909E-02 | 5.225E-02 | -3.1623E-01 | 1.03559E+00 | -1.3002E+00 | 6.8093E-01 | 0 |
| 2 | 14.1687 | 3.509E-01 | -7.5112E-01 | 2.4265E+00 | -4.56561E+00 | 5.23645E+00 | -4.08605E+00 | 0 |
| 4 | 10.6808 | -2.2134E-01 | -2.45386E+00 | 1.553071E+01 | -2.184669E+01 | -1.448691E+01 | -7.4E-04 | 0 |
| 5 | -0.8673 | 2.934E-01 | -8.8076E-01 | 1.44601E+00 | -1.38373E+00 | 1.632E-02 | 6.9065E-01 | 0 |
| 6 | -8.0093 | -5.9693E-01 | 3.6398E-01 | -5.768E-02 | -2.935E-02 | 5.216E-02 | -3.018E-02 | 4.87E-03 |
| 7 | -4.1062 | -3.4477E-01 | 2.4809E-01 | -1.2425E-01 | 3.489E-02 | -5.07E-03 | 1.34E-03 | -3.7E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.02 | printed | table 3 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length, F-number or field. The table gives a focal length of 1.894 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
