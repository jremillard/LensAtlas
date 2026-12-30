# Small camera lens, 3 elements, with the infrared filter between lens 2 and lens 3

- lens: US7095571B2/embodiment-1
- source: US7095571B2
- example: Table 1 in text.md
- type: camera phone lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8579
- wavelength_um: 0.5876
- reading: AI

## Description

A camera phone lens by Samsung Techwin Co., Ltd. from the patent "Lens system and portable device
employing the same". It has 3 elements and 4 aspheric surfaces. The focal length is 3.8579 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.11 | air |  |
| 2 | 1.88799 | 0.8 | 1.4874 / 70.4 | element 1 |
| 3 | 7.41497 | 0.54 | air |  |
| 4 | -5.73095 | 1.1 | 1.5247 / 56.6 | element 2, asphere |
| 5 | -1.62199 | 0.1 | air | asphere |
| 6 | infinity | 0.3 | 1.5168 / 64.2 | plate |
| 7 | infinity | 0.69 | air |  |
| 8 | -4.56488 | 0.76 | 1.607 / 27.6 | element 3, asphere |
| 9 | 2.38436 | 0.66 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 9.289409 | -9.29926E-02 | -2.13666E-02 | 5.76697E-03 | -9.51434E-02 |
| 5 | 0.220806 | -2.67368E-03 | -2.83598E-02 | 3.12522E-02 | -1.60052E-02 |
| 8 | 10 | -1.08744E-01 | 3.88674E-03 | 1.24078E-02 | -3.2684E-03 |
| 9 | -5.124037 | -6.05616E-02 | 1.02495E-02 | 6.97619E-05 | -2.43352E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance from the last surface to the image |  | 0.66 | mm | 0.02 | printed | distances of the surfaces from the aperture in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no f-number. The table gives 3.86 mm. The printed places of
  the surfaces put the sensor 0.66 mm behind the last one, and the calculation gives 0.665 mm.
- The table counts the distance of each surface from the aperture; the spaces here are the
  differences.
- The aspheric table names the 4th, 5th, 8th and 9th surface with the aperture as the first one, as
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
