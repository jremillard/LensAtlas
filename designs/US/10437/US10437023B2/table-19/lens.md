# Folded telephoto lens for a phone, 3 elements, 12 mm, f/3.2

- lens: US10437023B2/table-19
- source: US10437023B2
- example: Table 19, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 3.2
- half_field_deg: 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 12 mm at f/3.2,
with a half field of 14.25 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3526 | air | stop |
| 2 | 4.7591 | 0.5826 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.1303 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.1303 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.4 | air |  |
| 6 | -62.39 | 0.8 | 1.651 / 21.5 | asphere |
| 7 | 8 | 2.0287 | air | asphere |
| 8 | 2.7924 | 1.31 | 1.545 / 55.9 | asphere |
| 9 | 3.0772 | 4.2239 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.95143E-04 | -4.15865E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -6.41822E-03 | 3.07344E-03 | -4.98332E-04 | 2.84778E-05 | 8.82972E-06 | -1.63394E-06 |
| 7 | 0 | -1.24501E-02 | 4.81181E-03 | -9.38776E-04 | 1.63568E-04 | -1.59358E-05 | 2.82729E-07 |
| 8 | 0 | -1.56218E-02 | -1.9566E-04 | -4.58619E-05 | -9.76688E-06 | 3.1156E-06 | -4.01709E-07 |
| 9 | 0 | -1.13647E-02 | -4.84332E-04 | -1.97393E-04 | 7.89325E-05 | -1.21222E-05 | 6.35702E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
