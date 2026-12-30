# Folded mirror tele lens for a phone camera, 33.534 mm, f/1.95

- lens: US11428901B2/embodiment-4
- source: US11428901B2
- example: Embodiment 4 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.534
- f_number: 1.95
- half_field_deg: 4.57
- wavelength_um: 0.5876
- reading: AI

## Description

Flat tele lens for a phone camera. By AAC Optics Solutions Pte. Ltd., from the patent "Camera lens
of catadioptric optical system". The light enters through the outer ring of the first lens, goes
back from a mirror on the rear face of the second lens, forward again from a small mirror in the
middle of the first lens, and passes 1 small lens in front of the image. The lens is much shorter
than its focal length from the second mirror to the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.57 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 2.22, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 14.13925 | 3.582 | 1.5163 / 64.07 | S1 |
| 2 | even asphere | -113.466 | -0.678 | air | S2 |
| 3 | sphere | infinity | 3.102 | air | stop |
| 4 | even asphere | -11.64041 | 0.557 | 1.5806 / 60.08 | S3 |
| 5 | even asphere | -15.35171 | -0.557 | mirror | first mirror (S4) |
| 6 | even asphere | -11.64041 | -2.424 | air | S5 |
| 7 | even asphere | -113.466 | -2.937 | 1.5163 / 64.07 | S6 |
| 8 | even asphere | -6.38482 | 2.937 | mirror | second mirror (S7), radius 2.22 |
| 9 | even asphere | -113.466 | 1.087 | air | S8 |
| 10 | even asphere | -1.96544 | 1.814 | 1.9019 / 25.1 | S9 |
| 11 | even asphere | -3.37331 | 0.4 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.317 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4609 | -2.0556E-04 | 5.4159E-06 | -3.1402E-07 | 5.145E-09 | -1.1266E-10 | 2.7914E-12 | -3.891E-14 | 2.6575E-16 | -6.9802E-19 |
| 2 | 5.5497 | -6.2857E-04 | 2.356E-05 | -1.1453E-06 | 3.0617E-08 | -4.7132E-10 | 4.2594E-12 | -2.0805E-14 | 4.3673E-17 | -4.4595E-22 |
| 4 | -0.06344 | -2.1679E-04 | 3.8644E-05 | -2.0355E-06 | 6.3577E-08 | -1.2056E-09 | 1.4196E-11 | -1.0226E-13 | 4.1505E-16 | -7.2975E-19 |
| 5 | 0.014348 | -4.2113E-05 | 8.1592E-06 | -4.118E-07 | 1.1565E-08 | -2.0602E-10 | 2.4124E-12 | -1.8102E-14 | 7.8766E-17 | -1.5096E-19 |
| 6 | -0.06344 | -2.1679E-04 | 3.8644E-05 | -2.0355E-06 | 6.3577E-08 | -1.2056E-09 | 1.4196E-11 | -1.0226E-13 | 4.1505E-16 | -7.2975E-19 |
| 7 | 5.5497 | -6.2857E-04 | 2.356E-05 | -1.1453E-06 | 3.0617E-08 | -4.7132E-10 | 4.2594E-12 | -2.0805E-14 | 4.3673E-17 | -4.4595E-22 |
| 8 | 2.1853 | 2.3535E-05 | -3.8222E-03 | 5.0183E-03 | -4.1378E-03 | 2.1293E-03 | -6.8904E-04 | 1.3607E-04 | -1.4957E-05 | 7.0111E-07 |
| 9 | 5.5497 | -6.2857E-04 | 2.356E-05 | -1.1453E-06 | 3.0617E-08 | -4.7132E-10 | 4.2594E-12 | -2.0805E-14 | 4.3673E-17 | -4.4595E-22 |
| 10 | -0.50079 | -9.7894E-03 | 1.9765E-02 | -4.8013E-02 | 6.1995E-02 | -4.9202E-02 | 2.438E-02 | -7.3413E-03 | 1.2266E-03 | -8.708E-05 |
| 11 | -0.68872 | -8.7807E-03 | 4.3033E-03 | -4.1021E-03 | 2.4239E-03 | -8.8453E-04 | 2.0066E-04 | -2.7549E-05 | 2.0921E-06 | -6.7357E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 33.534 | mm | 0.05 | printed | Embodiment 4 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -13.427 | mm | 0.01 | printed | Embodiment 4 in text.md |
| IH | image height | half field 4.57 degrees, distortion included | 2.619 | mm | 0.06 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.002 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
