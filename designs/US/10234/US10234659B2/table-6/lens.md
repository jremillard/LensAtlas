# Folded telephoto lens for a phone, 4 elements, 10 mm, f/2.4

- lens: US10234659B2/table-6
- source: US10234659B2
- example: Table 6, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.4
- half_field_deg: 14.05
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with four
refractive lenses". It has 4 elements with 7 aspheric surfaces. The focal length is 10 mm at f/2.4,
with a half field of 14.05 degrees. A prism bends the light by 90 degrees between the first lens and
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
- Half field: 14.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 4.369 | 0.778 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.283 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.283 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.05 | air |  |
| 6 | 6.325 | 0.642 | 1.651 / 21.5 | asphere |
| 7 | 2.769 | 1.386 | air | asphere |
| 8 | 3.213 | 1.487 | 1.545 / 55.9 | asphere |
| 9 | 8.079 | 0.996 | air | asphere |
| 10 | 8.934 | 0.861 | 1.545 / 55.9 | asphere |
| 11 | 3.949 | 1.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 13 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.185992E-04 | -4.9931E-06 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.418232E-02 | 1.831987E-03 | 1.01526E-05 | -9.750139E-06 | 0 | 0 |
| 7 | 0 | -3.555325E-02 | 2.448378E-03 | -1.020881E-04 | -1.063693E-05 | 0 | 0 |
| 8 | 0 | -1.82481E-03 | -5.056339E-04 | 7.150725E-07 | -2.004868E-06 | 0 | 0 |
| 9 | 0 | -2.536181E-03 | 6.020578E-04 | -1.855878E-04 | -1.754149E-05 | 3.933255E-06 | -1.541867E-07 |
| 10 | 0 | -4.430967E-02 | 1.271181E-03 | 2.677368E-04 | -1.277254E-05 | 3.214856E-07 | 0 |
| 11 | 0 | -4.24925E-02 | 3.916083E-03 | -1.401346E-04 | 4.477309E-06 | -3.308677E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
