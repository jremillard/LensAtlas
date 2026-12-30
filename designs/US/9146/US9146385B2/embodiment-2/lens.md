# Phone camera lens, 6 elements, 4.33 mm

- lens: US9146385B2/embodiment-2
- source: US9146385B2
- example: Embodiment 2, Tables 3 and 4, in text.md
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
| 1 | 1.97 | 0.666 | 1.5465 / 56.1 | element 1, asphere |
| 2 | -12.393 | 0.109 | air | asphere |
| 3 | 4.752 | 0.321 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.74 | 0.336 | air | asphere |
| 5 | -28.594 | 0.3 | 1.5465 / 56.1 | element 3, asphere |
| 6 | -14.862 | 0.07 | air | asphere |
| 7 | 8.512 | 0.439 | 1.5465 / 56.1 | element 4, asphere |
| 8 | 13.148 | 0.445 | air | asphere |
| 9 | -2.455 | 0.748 | 1.5465 / 56.1 | element 5, asphere |
| 10 | -0.912 | 0.1 | air | asphere |
| 11 | 6.558 | 0.575 | 1.5465 / 56.1 | element 6, asphere |
| 12 | 1.017 | 0.34 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.1 | filter |
| 14 | infinity | 0.8494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1E-03 | -1.6E-02 | 2E-02 | -1.7E-02 | 0 |
| 2 | 0 | -4.9E-02 | 1.42E-01 | -1.64E-01 | 5.4E-02 | 0 |
| 3 | 0 | -1.72E-01 | 3.52E-01 | -3.6E-01 | 1.47E-01 | -1E-02 |
| 4 | 0 | -1.91E-01 | 2.96E-01 | -2.4E-01 | 8.1E-02 | 0 |
| 5 | 0 | -7.1E-02 | 6.4E-02 | -7E-03 | -1.5E-02 | 0 |
| 6 | 0 | -2.9E-02 | 4.2E-02 | -1.9E-02 | -1E-03 | 0 |
| 7 | 0 | -4.6E-02 | -8E-03 | 0 | 1E-03 | 0 |
| 8 | 0 | -3.1E-02 | -4E-03 | -4E-03 | 0 | 0 |
| 9 | -6.575 | -5E-02 | 5E-02 | -3.4E-02 | 1.1E-02 | -2E-03 |
| 10 | -3.544 | -9.7E-02 | 6.4E-02 | -3.2E-02 | 1.1E-02 | -1E-03 |
| 11 | 0 | -4.4E-02 | -3E-03 | 4E-03 | -1E-03 | 0 |
| 12 | -6.28 | -4.3E-02 | 9E-03 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.85 | mm | 0.004 | printed | last thickness of the sister embodiment 3, Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the filter is missing in Table 3. The table has the paraxial image distance; the
  other embodiments print 0.847 and 0.850.
- The patent prints no focal length and no F-number for the examples. The focal length of the table
  is 4.333 mm.
- The expected value is the one of embodiment 3, because Table 3 prints none.
- The table was read by an AI from the text of the patent and traced before it was taken.
