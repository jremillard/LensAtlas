# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-12
- source: US12204076B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on folded telephoto lenses for telephones. It
has 5 elements and 7 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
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

| position | focal length | object distance | F-number | half field (deg) | d16 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | -1.2378 |
| 2 | not given | 1000 | not given | not given | -1.4326 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.75 | air |  |
| 2 | sphere | infinity | -0.75 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | conic | 3.556 | 1.4952 | 1.544 / 56.1 | element 1 |
| 5 | sphere | infinity | 0.1209 | air |  |
| 6 | even asphere | 8.933 | 0.4773 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | 3.977 | 0.8067 | air |  |
| 8 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 9 | sphere | infinity | -2.4 | mirror | element 3 |
| 10 | sphere | infinity | -1.0007 | air |  |
| 11 | even asphere | 19.925 | -0.4773 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -8.852 | -1.2389 | air |  |
| 13 | even asphere | -4.679 | -0.5946 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | -5.802 | -1.2507 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | d16 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0199312 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.2724E-03 | 8.19742E-05 | 0 | 0 |
| 7 | 0 | -4.85039E-05 | 5.29461E-04 | -7.64021E-05 | 2.05357E-05 |
| 11 | 0 | 1.43044E-02 | 5.9424E-04 | 6.49751E-05 | 0 |
| 12 | 0 | 1.15308E-02 | 4.31319E-04 | -2.96326E-05 | 0 |
| 13 | 0 | 5.2638E-03 | -8.40412E-05 | 0 | 0 |
| 14 | 0 | 6.58069E-03 | -2.5487E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- The lenses are those of example 11. Here the stop lies in front of the first lens.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
