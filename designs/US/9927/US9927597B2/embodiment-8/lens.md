# Phone lens, 6 elements, 1.3985 mm, f/2.8

- lens: US9927597B2/embodiment-8
- source: US9927597B2
- example: Embodiment 8, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3985
- f_number: 2.8
- half_field_deg: 66
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.3985 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.2272 | 1.546 / 56.093 | asphere |
| 2 | 1.144 | 0.1979 | air | asphere |
| 3 | 2.3889 | 0.3069 | 1.646 / 23.517 | asphere |
| 4 | 27.7675 | 0.0279 | air | asphere |
| 5 | infinity | -0.0183 | air | stop |
| 6 | 2.1245 | 0.3927 | 1.546 / 56.093 | asphere |
| 7 | -0.7271 | 0.0307 | air | asphere |
| 8 | -2.4003 | 0.2568 | 1.646 / 23.517 | asphere |
| 9 | 1.9471 | 0.1419 | air | asphere |
| 10 | -2.0675 | 0.6406 | 1.546 / 56.093 | asphere |
| 11 | -0.5381 | 0.0827 | air | asphere |
| 12 | 1.1327 | 0.3326 | 1.546 / 56.093 | asphere |
| 13 | 0.4342 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.2491 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -33.2683 | 1.538E-01 | -2.121E-01 | 2.073E-01 | -5.61E-02 |
| 2 | 0 | 3.919E-01 | -1.44E-01 | 1.7372E+00 | -4.0464E+00 |
| 3 | -31.5579 | -1.439E-01 | -1.0791E+00 | -5.913E+00 | 2.19926E+01 |
| 4 | 0 | -4.76E-01 | -2.372E+00 | 1.86861E+01 | 1.331698E+02 |
| 6 | 8.3871 | -1.646E-01 | -3.623E+00 | 2.31098E+01 | -4.75225E+01 |
| 7 | -2.5851 | -1.5921E+00 | -2.9112E+00 | 1.72962E+01 | -9.06614E+01 |
| 8 | 21.7123 | -1.7799E+00 | -3.8691E+00 | 8.4358E+00 | -1.37596E+01 |
| 9 | 2.6973 | -5.757E-01 | -5.142E-01 | 3.7063E+00 | -7.4891E+00 |
| 10 | -4.5849 | 2.988E-01 | -4.71E-02 | -6.381E-01 | -1.107E-01 |
| 11 | -0.7736 | 6.361E-01 | -1.0071E+00 | 1.2052E+00 | -4.517E-01 |
| 12 | -15.8182 | -2.454E-01 | -1.5E-03 | 9.81E-02 | -1.15E-02 |
| 13 | -3.5103 | -2.54E-01 | 2.249E-01 | -1.458E-01 | 5.67E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3985 | mm | 0.00559 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 132 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
