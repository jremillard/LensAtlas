# Camera lens, 4 elements, 7 mm, f/2.8

- lens: US6985306B2/embodiment-2
- source: US6985306B2
- example: Embodiment 2, tables 4 to 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.8
- half_field_deg: 21.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Photographing lens". It has 4 elements and
3 aspheric surfaces. The focal length is 7 mm at f/2.8, with a half field of 21.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | infinity | 0.2 | air |  |
| 3 | 6.187 | 2 | 1.834 / 37.3 | element 1 |
| 4 | -4.758 | 1 | 1.84666 / 23.8 | element 2 |
| 5 | 46.913 | 1.48 | air |  |
| 6 | -3.161 | 1.68 | 1.50914 / 56.4 | element 3, asphere |
| 7 | -3.096 | 0.26 | air |  |
| 8 | 4.125 | 1.67 | 1.50914 / 56.4 | element 4, asphere |
| 9 | 4.218 | 1 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 | plate |
| 11 | infinity | 1.105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -6.1406894 | -1.842411E-02 | 1.430406E-03 | -6.253182E-05 | -2.576304E-07 | -2.119445E-07 |
| 8 | -17.3437272 | 1.787683E-02 | -5.224963E-03 | 3.504123E-04 | 3.626451E-06 | -1.939507E-06 |
| 9 | -7.0182006 | 1.992966E-02 | -4.456463E-03 | 1.046913E-04 | 4.122121E-05 | -3.233493E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.105 | mm | 0.03 | printed | Embodiment 2, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
