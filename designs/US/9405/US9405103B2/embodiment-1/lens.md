# Phone camera lens, 5 elements, 4.44 mm

- lens: US9405103B2/embodiment-1
- source: US9405103B2
- example: Embodiment 1, Tables 2 and 6, in text.md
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
| 1 | 1.6038 | 0.6224 | 1.533 / 55.856 | element 1, asphere |
| 2 | -40.8339 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 14.8692 | 0.2821 | 1.647 / 22.434 | element 2, asphere |
| 5 | 2.9395 | 0.5037 | air | asphere |
| 6 | -7.9943 | 0.4 | 1.533 / 55.856 | element 3, asphere |
| 7 | -3.4379 | 0.2808 | air | asphere |
| 8 | -1.4112 | 0.5807 | 1.533 / 55.856 | element 4, asphere |
| 9 | -1.6218 | 0.1021 | air | asphere |
| 10 | 3.6104 | 1.2435 | 1.533 / 55.856 | element 5, asphere |
| 11 | 1.8527 | 0.28 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | filter |
| 13 | infinity | 0.8055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1757 | 3E-03 | -1.1E-03 | -2.68E-02 | 2.76E-02 | -2.73E-02 |
| 2 | 0 | -2.73E-02 | 4.38E-02 | -4.54E-02 | -1.89E-02 | 1.84E-02 |
| 4 | 0 | -1.18E-02 | 7.93E-02 | -3.63E-02 | 1.63E-02 | 3.9E-03 |
| 5 | 2.8829 | 5E-04 | 6.55E-02 | -4.9E-03 | 1.21E-02 | 3.48E-02 |
| 6 | 0 | -1.068E-01 | -2.05E-02 | -2.9E-03 | 1.99E-02 | 3.23E-02 |
| 7 | 0 | -4.13E-02 | -4.5E-02 | 2.33E-02 | 2.4E-03 | 6.7E-03 |
| 8 | -6.3514 | -3.95E-03 | 1.05E-02 | -2.09E-02 | 6E-03 | 5E-04 |
| 9 | -1.3766 | 1.09E-02 | -8.8E-03 | 9.4E-03 | -3.7E-03 | 2E-04 |
| 10 | -31.8401 | -9.81E-02 | 2.18E-02 | -8E-04 | 0 | 0 |
| 11 | -6.1129 | -4.48E-02 | 1.23E-02 | -2.8E-03 | 3E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.8055 | mm | 0.0075 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The focal length of the table is 4.438 mm.
- The table prints no glass for the infrared filter (surface 12). The file takes 1.517 / 64.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
