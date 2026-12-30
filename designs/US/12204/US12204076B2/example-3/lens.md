# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-3
- source: US12204076B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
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
| 1 | 14 | infinity | 2.8 | 9.5 | 0.3687 |
| 2 | not given | 500 | not given | not given | 0.5841 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.75 | air |  |
| 2 | sphere | infinity | -0.75 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 4.338 | 1.2309 | 1.544 / 56.1 | element 1 |
| 5 | even asphere | -18.372 | 0.1001 | air |  |
| 6 | even asphere | -7.831 | 0.3003 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | -41.341 | d7 | air |  |
| 8 | sphere | infinity | 2.5 | 1.516 / 64.1 | prism |
| 9 | sphere | infinity | -2.5 | mirror | element 3 |
| 10 | sphere | infinity | -2.2538 | air |  |
| 11 | even asphere | -24.767 | -0.3 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -4.726 | -2.3748 | air |  |
| 13 | even asphere | -3.28 | -0.4299 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | -3.249 | -0.6499 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | -0.6913 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -1.14413857 | 2.25289E-03 | -4.35985E-04 | 1.58126E-04 | -2.19956E-05 | 1.26707E-06 | 0 |
| 5 | 0 | -1.44949E-04 | 8.53033E-04 | -2.98583E-05 | -4.00958E-05 | 6.97172E-06 | -3.43148E-07 |
| 6 | 0 | 1.69726E-02 | -1.80031E-03 | 7.69661E-05 | 2.47266E-07 | 0 | 0 |
| 7 | -7 | 1.84888E-02 | -2.91139E-03 | 3.3752E-04 | -2.07874E-05 | 6.34032E-07 | 0 |
| 11 | 0 | 1.90995E-02 | 3.44071E-04 | -1.04565E-04 | 0 | 0 | 0 |
| 12 | 0 | 1.63295E-02 | 4.10809E-05 | -1.16671E-04 | 0 | 0 | 0 |
| 13 | 0 | 9.69672E-03 | 5.27266E-05 | 5.46157E-06 | 0 | 0 | 0 |
| 14 | 0 | 1.3998E-02 | 1.30106E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
