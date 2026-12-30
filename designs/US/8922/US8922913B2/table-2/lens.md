# Wide-angle wafer lens, 1.63 mm f/3.2, 91 degrees, example 2

- lens: US8922913B2/table-2
- source: US8922913B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 3.2
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by OmniVision from the patent "Five-aspheric-surface wafer-level lens
systems having wide viewing angle". Lenses of plastic are molded onto three glass plates, many at
once on a whole wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 2 | infinity | 0.02 | 1.511 / 57 |  |
| 3 | 1.694 | 1.157 | air | asphere |
| 4 | 0.659 | 0.256 | 1.520 / 50 | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 7 | infinity | 0 | air | aperture stop |
| 8 | infinity | 0.147 | 1.595 / 30 |  |
| 9 | 1.83 | 0.58 | air | asphere |
| 10 | 2.033 | 0.095 | 1.511 / 57 | asphere |
| 11 | infinity | 0 | air |  |
| 12 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 13 | infinity | 0.191 | 1.511 / 57 |  |
| 14 | 19.254 | 0.541 | air | asphere |
| 15 | infinity | 0.4 | 1.517 / 63 | cover glass |
| 16 | infinity | 0.04 | air |  |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.2092 | -2.76E-02 | -1.35E-02 | 1.58E-02 | -4.6E-03 | -2E-04 |
| 4 | -0.1514 | -9.54E-02 | 1.893E-01 | -9.376E-01 | 3.04E+00 | 0 |
| 9 | 0.9264 | 7.763E-01 | -4.2115E+00 | 6.07413E+01 | -2.274082E+02 | 0 |
| 10 | -18.9239 | 3.29E-02 | -2.04E-01 | -2E-03 | 5.72E-02 | 3.8E-03 |
| 14 | 190.8021 | 1.543E-01 | -2.532E-01 | 8.57E-02 | -1.3E-02 | -3.5E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.006 | printed | head of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with a stop of 0.3 mm, points at 0, 15 and 30 degrees are blurred over 0.4, 0.9,
  1.8 micrometers rms, so the aspheric terms are right.
- The table prints an object distance of 0.400. The lens is in focus for an object far away, so this
  is 0.4 m; the object is taken at infinity.
- Planes that touch have a thickness of zero, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
