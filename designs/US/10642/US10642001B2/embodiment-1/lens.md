# Phone camera lens, 5 elements, 3.437 mm, f/2

- lens: US10642001B2/embodiment-1
- source: US10642001B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.437
- f_number: 2.0
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens with five plastic lenses by AAC.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.24 behind surface 1, as printed in the patent.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3863 | 0.557 | 1.5439 / 55.95 | asphere |
| 2 | 10.06405 | 0.066 | air | asphere |
| 3 | -9.83957 | 0.24 | 1.6614 / 20.41 | asphere |
| 4 | 17.78592 | 0.344 | air | asphere |
| 5 | 9.02368 | 0.235 | 1.6614 / 20.41 | asphere |
| 6 | 4.88827 | 0.162 | air | asphere |
| 7 | -5.84815 | 0.787 | 1.5439 / 55.95 | asphere |
| 8 | -1.2896 | 0.475 | air | asphere |
| 9 | 194.68379 | 0.36 | 1.5439 / 55.95 | asphere |
| 10 | 1.39173 | 0.4 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.338 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.4191 | 1.295E-01 | -2.895E-02 | -1.1269E-01 | 3.8578E-01 | -5.9751E-01 | 4.5806E-01 | -1.8315E-01 |
| 2 | 0 | -6.4349E-02 | 1.8067E-01 | -2.3042E-01 | 1.5431E-01 | -8.2151E-01 | 1.3167E+00 | -6.3471E-01 |
| 3 | 0 | -9.7663E-03 | 4.6439E-01 | -1.0673E+00 | 1.3508E+00 | -1.2852E+00 | 1.0059E+00 | -3.7234E-01 |
| 4 | 171.43 | -6.5832E-02 | 3.7855E-01 | -7.977E-01 | 1.5813E+00 | -2.6814E+00 | 2.5496E+00 | -9.5584E-01 |
| 5 | 21.528 | -4.1671E-01 | 1.5412E-01 | -1.2704E-01 | -3.3645E-01 | 7.5128E-01 | -1.576E-01 | -2.1417E-01 |
| 6 | -34.732 | -3.0036E-01 | 9.6782E-02 | 1.2859E-01 | -2.6323E-01 | 2.6222E-01 | 7.3456E-02 | -1.0761E-01 |
| 7 | 17.568 | -4.233E-02 | -2.3339E-02 | 2.7348E-01 | -3.088E-01 | 2.0072E-01 | -6.7597E-02 | 1.7929E-02 |
| 8 | -1.6393 | 2.4287E-02 | -6.3071E-02 | 1.5183E-01 | -9.359E-02 | 2.4306E-02 | -2.7843E-03 | 1.0441E-04 |
| 9 | 0 | -4.2356E-01 | 4.7222E-01 | -3.2814E-01 | 1.4082E-01 | -3.4905E-02 | 4.5775E-03 | -2.4612E-04 |
| 10 | -10.307 | -1.7857E-01 | 1.4458E-01 | -7.7704E-02 | 2.5548E-02 | -5.0326E-03 | 5.4269E-04 | -2.4233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.437 | mm | 0.0137 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
