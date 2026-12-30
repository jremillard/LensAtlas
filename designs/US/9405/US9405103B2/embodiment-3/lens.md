# Phone camera lens, 5 elements, 4.43 mm

- lens: US9405103B2/embodiment-3
- source: US9405103B2
- example: Embodiment 3, Tables 4 and 8, in text.md
- type: miniature camera lens
- elements: 5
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

A phone camera lens by Samsung with five plastic lenses. All faces are aspheric; the stop is behind
the first lens.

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
| 1 | 1.6073 | 0.6583 | 1.533 / 55.856 | element 1, asphere |
| 2 | -17.316 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 7.575 | 0.2718 | 1.647 / 22.434 | element 2, asphere |
| 5 | 2.2322 | 0.4605 | air | asphere |
| 6 | -9.6718 | 0.4 | 1.533 / 55.856 | element 3, asphere |
| 7 | -4.0986 | 0.3232 | air | asphere |
| 8 | -1.352 | 0.4777 | 1.533 / 55.856 | element 4, asphere |
| 9 | -1.5259 | 0.123 | air | asphere |
| 10 | 3.5696 | 1.2155 | 1.533 / 55.856 | element 5, asphere |
| 11 | 1.992 | 0.28 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | filter |
| 13 | infinity | 0.8028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.2 | 2E-03 | -3E-03 | -3.02E-02 | 3.73E-02 | -2.95E-02 |
| 2 | 0 | -4.2E-03 | 3.83E-02 | -5.83E-02 | -5.5E-03 | 1.03E-02 |
| 4 | 0 | -1.57E-02 | 9.63E-02 | -2.15E-02 | -5.9E-02 | 4.66E-02 |
| 5 | 1.1431 | -3.12E-02 | 1.045E-01 | -2.24E-02 | 8.6E-03 | 3.48E-02 |
| 6 | 0 | -1.036E-01 | -7.3E-03 | -1.5E-03 | -7.3E-03 | 6.07E-02 |
| 7 | 0 | -4.51E-02 | -4.99E-02 | 1.96E-02 | 3.2E-03 | 9.9E-03 |
| 8 | -5.7464 | -4.29E-02 | 1E-04 | -2.48E-02 | 1.08E-02 | 4.7E-03 |
| 9 | -1.7203 | 1.21E-02 | -1.02E-02 | 1.16E-02 | -2.6E-03 | 3E-04 |
| 10 | -34.244 | -8.71E-02 | 2.28E-02 | -1.1E-03 | -1E-04 | 0 |
| 11 | -7.251 | -4.26E-02 | 1.11E-02 | -2.6E-03 | 3E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.8028 | mm | 0.008 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The focal length of the table is 4.435 mm.
- The table prints no glass for the infrared filter (surface 12). The file takes 1.517 / 64.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
