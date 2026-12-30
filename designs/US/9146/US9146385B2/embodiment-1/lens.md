# Phone camera lens, 6 elements, 4.25 mm

- lens: US9146385B2/embodiment-1
- source: US9146385B2
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: miniature camera lens
- elements: 6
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

A phone camera lens with six plastic lenses. All faces are aspheric; the third and fourth lenses are
weak and correct the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.025 | 0.674 | 1.546 / 56.1 | element 1, asphere |
| 2 | -25.778 | 0.113 | air | asphere |
| 3 | 4.313 | 0.3 | 1.638 / 23.4 | element 2, asphere |
| 4 | 1.674 | 0.247 | air | asphere |
| 5 | 3.16 | 0.326 | 1.638 / 23.4 | element 3, asphere |
| 6 | 3.269 | 0.1 | air | asphere |
| 7 | 12.177 | 0.473 | 1.546 / 56.1 | element 4, asphere |
| 8 | -18.489 | 0.426 | air | asphere |
| 9 | -2.199 | 0.596 | 1.546 / 56.1 | element 5, asphere |
| 10 | -0.993 | 0.1 | air | asphere |
| 11 | 5.73 | 0.689 | 1.546 / 56.1 | element 6, asphere |
| 12 | 1.172 | 0.335 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.1 | filter |
| 14 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -5.3E-03 | -9.2E-03 | 9.3E-03 | -1.1E-02 | 0 |
| 2 | 0 | -5.87E-02 | 1.333E-01 | -1.503E-01 | 5.1E-02 | 0 |
| 3 | 0 | -1.641E-01 | 3.356E-01 | -3.475E-01 | 1.506E-01 | -1.347E-02 |
| 4 | 0 | -1.833E-01 | 2.803E-01 | -2.369E-01 | 7.99E-02 | 0 |
| 5 | 0 | -1.051E-01 | -9.9E-03 | 1.41E-02 | -1.19E-02 | 0 |
| 6 | 0 | -7.68E-02 | -1.94E-02 | 7.3E-03 | -1.4E-03 | 0 |
| 7 | 0 | -5.18E-02 | 3.52E-02 | -3.4E-03 | -2E-03 | 0 |
| 8 | 0 | -3.82E-02 | 3.88E-02 | -1.25E-02 | -8E-04 | 0 |
| 9 | -4.5602 | -4.53E-02 | 6.28E-02 | -3.4E-02 | 8.3E-03 | -1.9E-03 |
| 10 | -3.3101 | -8.77E-02 | 7.18E-02 | -3.09E-02 | 1.07E-02 | -1.6E-03 |
| 11 | 0 | -4.38E-02 | -9E-04 | 3.7E-03 | -7E-04 | 1E-04 |
| 12 | -6.5277 | -3.947E-02 | 8.6E-03 | -1.8E-03 | 2E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.847 | mm | 0.004 | printed | last thickness of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 4 is printed as 2.247 in Table 1. It is read as 0.247 (the other
  embodiments have 0.336 and 0.355): the image is then at 0.849, printed 0.847. As printed, it would
  be at 0.247 and strongly blurred.
- The patent prints no focal length and no F-number for the examples. The focal length of the table
  is 4.255 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
