# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-2
- source: US12204076B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on folded telephoto lenses for telephones. It
has 5 elements and 8 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 9.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 17, plane.

| position | focal length | object distance | F-number | half field (deg) | d7 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 9.5 | 0.4594 |
| 2 | not given | 500 | not given | not given | 0.7756 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.75 | air |  |
| 2 | sphere | infinity | -0.75 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 4.482 | 1.2406 | 1.544 / 56.1 | element 1 |
| 5 | even asphere | -30.806 | 0.1 | air |  |
| 6 | even asphere | -9.962 | 0.3 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | 387.112 | d7 | air |  |
| 8 | sphere | infinity | 2.5 | air |  |
| 9 | sphere | infinity | -2.5 | mirror | element 3 |
| 10 | sphere | infinity | -1.2921 | air |  |
| 11 | even asphere | -4.391 | -0.46 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -2.87 | -1.8939 | air |  |
| 13 | even asphere | -4.509 | -1.0328 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | -4.336 | -0.6616 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | -0.8596 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -1.20747815 | 2.18925E-03 | -4.15897E-04 | 1.57623E-04 | -2.2593E-05 | 1.25335E-06 | 0 |
| 5 | 0 | -7.43087E-05 | 8.40447E-04 | -3.24246E-05 | -4.0705E-05 | 7.10947E-06 | -3.45484E-07 |
| 6 | 0 | 1.69399E-02 | -1.79418E-03 | 7.82291E-05 | 5.06342E-07 | 0 | 0 |
| 7 | 0 | 1.88597E-02 | -2.9069E-03 | 3.47662E-04 | -1.97174E-05 | 3.39851E-07 | 0 |
| 11 | 0 | 1.01087E-02 | 1.11881E-03 | -7.70792E-05 | 0 | 0 | 0 |
| 12 | 0 | 1.39314E-02 | 1.23303E-03 | -3.71598E-05 | 0 | 0 | 0 |
| 13 | 0 | 1.27671E-02 | -1.14186E-04 | 3.59233E-05 | 0 | 0 | 0 |
| 14 | 0 | 1.85383E-02 | -1.75209E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- **Misprint:** the conic constant of surface 4 is printed as 1.20747815 without a minus sign. Table
  3C has -1.14413857 at the same place, and only with -1.20747815 do real rays meet in a point
  (0.002 mm, against 2.3 mm).
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
