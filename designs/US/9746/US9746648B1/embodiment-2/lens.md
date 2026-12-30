# Infrared lens, 4 elements, 1.24 mm, f/1.4

- lens: US9746648B1/embodiment-2
- source: US9746648B1
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.24
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.24 mm at f/1.4, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | -2.076 | 0.27 | 1.5264 / 56.000 | asphere |
| 3 | -2.155 | 0.164 | air | asphere |
| 4 | infinity | -0.043 | air | stop |
| 5 | 2.343 | 0.525 | 1.5264 / 56.000 | asphere |
| 6 | -1.187 | 0.278 | air | asphere |
| 7 | -0.438 | 0.339 | 1.6149 / 23.970 | asphere |
| 8 | -0.509 | 0.032 | air | asphere |
| 9 | 0.765 | 0.279 | 1.6149 / 23.970 | asphere |
| 10 | 0.77 | 0.54 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.045 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -19.344 | 6.3906E-01 | -6.4418E-01 | -3.3596E-01 | 1.0656E+00 | -1.0869E+00 | -1.3562E+00 |
| 3 | -41.274 | 1.7297E+00 | -4.1896E+00 | 1.891E+01 | -6.8506E+01 | 9.7292E+01 | -5.5061E+01 |
| 5 | 19.796 | 1.0624E+00 | -6.3821E+00 | 1.9827E+01 | -1.0523E+02 | 4.6618E+02 | -1.1116E+03 |
| 6 | -1.3866 | 1.0126E-01 | -2.5618E+00 | 9.5996E+00 | -1.261E+00 | -9.3848E+01 | 1.448E+02 |
| 7 | -0.53218 | 1.9722E+00 | -1.2814E+00 | -2.4069E+01 | 2.3699E+02 | -7.0542E+02 | 7.9489E+02 |
| 8 | -1.9814 | -1.2325E+00 | 9.2894E+00 | -4.8854E+01 | 1.444E+02 | -2.1489E+02 | 1.338E+02 |
| 9 | -7.4578 | -4.8679E-01 | 6.89E+00 | -3.9822E+01 | 1.1264E+02 | -1.6479E+02 | 9.6151E+01 |
| 10 | -5.562 | -1.3429E+00 | 9.4017E+00 | -3.8079E+01 | 8.6181E+01 | -1.0539E+02 | 5.3559E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.00744 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5264 in place
  of 1.535, 1.6149 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
