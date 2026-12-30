# Wide-angle lens, 5 elements, 1.203 mm, f/2.1

- lens: US11841483B2/embodiment-10
- source: US11841483B2
- example: Embodiment 10 (optical lens 10j), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.203
- f_number: 2.1
- half_field_deg: 100.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 5 elements and seven
aspheric surfaces. The focal length is 1.203 mm at f/2.1, with a half field of 100.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.944 | 0.6 | 1.7 / 55.5 | element 1 |
| 2 | 3.95 | 2.478 | air |  |
| 3 | -2.396 | 0.7 | 1.51 / 56.8 | element 2, asphere |
| 4 | 5.821 | 1.563 | air | asphere |
| 5 | 9.036 | 3.581 | 1.61 / 26 | element 3, asphere |
| 6 | -4.267 | -0.082 | air | asphere |
| 7 | infinity | 0.661 | air | stop |
| 8 | 1.681 | 0.544 | 1.64 / 23.1 | element 4, asphere |
| 9 | 0.62 | 2.835 | 1.53 / 55.4 | element 5, asphere |
| 10 | -2.317 | 0.352 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | infrared cut filter |
| 12 | infinity | 0.527 | air |  |
| 13 | infinity | 0.4 | 1.52 / 64.2 | cover glass |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -13.687 | 0 | 0 | 1.538E-02 | 0 | -1.367E-03 | 0 | 5.913E-05 | 0 | -9.73E-07 | 0 | 0 | 0 | 0 |
| 4 | 7.755 | 0 | 0 | 1.503E-01 | -3.632E-02 | -6.418E-02 | -6.09E-03 | 6.541E-02 | 7.43858E-03 | -3.46061E-02 | -1E-03 | 1E-02 | -2.635E-04 | -1.078E-03 |
| 5 | 12.285 | 0 | 0 | -2.162E-02 | 0 | 1.293E-03 | 0 | 2.85E-04 | 0 | -1.294E-03 | 0 | 0 | 0 | 0 |
| 6 | -1.34 | 0 | 0 | -5.499E-02 | 0 | 2.627E-02 | 0 | -1.363E-02 | 0 | 4.561E-03 | 0 | 0 | 0 | 0 |
| 8 | -0.149 | 0 | 0 | -8.593E-02 | 0 | 1.969E-02 | 0 | -8.101E-03 | 0 | 6.129E-04 | 0 | 0 | 0 | 0 |
| 9 | -1.031 | 0 | 4.58E-02 | -7.514E-02 | -9.335E-02 | 1.296E-01 | 6.053E-03 | -6.847E-02 | 3.240348E-02 | -9.6494E-03 | 1.2E-02 | -1.4E-02 | 8.136E-03 | -1.894E-03 |
| 10 | -44.16 | 1.644E-01 | -1.935E-01 | 5.056E-02 | -2.653E-02 | 6.82E-02 | -9.894E-02 | 1.05E-01 | -7.4004127E-02 | 3.1358759E-02 | -1E-02 | 2E-03 | 3.436E-04 | -2.738E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.203 | mm | 0.02 | printed | table 19 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.29 % off the printed
  one and the image lies 68 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 26 micrometers.
- Some terms of the surfaces 4, 9 and 10 are printed with three decimals only (A11, A12).
- The table was read by an AI from the text of the patent and traced before it was taken.
