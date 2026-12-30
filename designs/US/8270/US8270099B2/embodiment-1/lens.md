# Miniature camera lens, 2 elements

- lens: US8270099B2/embodiment-1
- source: US8270099B2
- example: Embodiment 1, tables 1 and 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Hon Hai from the patent "Compact lens system". It has 2 elements with
aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 0.61 | 0.39 | 1.53 / 56.0 | element 1, asphere |
| 3 | 1.16 | 0.46 | air | asphere |
| 4 | 2.34 | 0.4 | 1.58 / 31.0 | element 2, asphere |
| 5 | 3.98 | 0.06 | air | asphere |
| 6 | infinity | 0.21 | 1.52 / 58.6 | filter |
| 7 | infinity | 0.05 | air |  |
| 8 | infinity | 0.4 | 1.52 / 58.6 | cover glass |
| 9 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.8383 | 2.1438E+00 | -1.07091E+01 | 1.105179E+02 | -4.054218E+02 |
| 3 | 1.6852 | 1.1168E+00 | -8.4046E+00 | 1.303444E+02 | -3.222342E+02 |
| 4 | -6.214 | -7.992E-01 | -3.9445E+00 | 2.43002E+01 | -5.7772E+01 |
| 5 | -4.2374 | -3.639E-01 | -1.7585E+00 | 4.6444E+00 | -5.0542E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.08 | mm | 0.06 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for this example; the table gives 1.688 mm. The paraxial focus
  lies 0.05 mm behind the printed image plane. Real rays are sharp in between (0.001 mm RMS, 0.04 mm
  behind it).
- The table was read by an AI from the text of the patent and traced before it was taken.
