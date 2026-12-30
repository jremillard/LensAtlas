# Folded mirror tele lens for a phone camera, 20.075 mm, f/1.85

- lens: US11372220B2/embodiment-2
- source: US11372220B2
- example: Embodiment 2 in text.md
- type: catadioptric camera lens
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.075
- f_number: 1.85
- half_field_deg: 5.635
- wavelength_um: 0.5876
- reading: AI

## Description

Flat tele lens for a phone camera. By AAC Optics Solutions Pte. Ltd., from the patent "Camera lens
of catadioptric optical system". The light enters through the outer ring of the first lens, goes
back from a mirror on the rear face of the second lens, forward again from a small mirror in the
middle of the first lens, and passes 2 small lenses in front of the image. The lens is much shorter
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
- Half field: 5.635 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 2.2, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 22.06493 | 3.241 | 1.8052 / 40.89 | S1 |
| 2 | even asphere | -71.82522 | -0.03 | air | S2 |
| 3 | sphere | infinity | 1.595 | air | stop |
| 4 | even asphere | -11.1648 | 0.9 | 1.7503 / 44.94 | S3 |
| 5 | even asphere | -13.71946 | -0.9 | mirror | first mirror (S4) |
| 6 | even asphere | -11.1648 | -1.565 | air | S5 |
| 7 | even asphere | -71.82522 | -2.925 | 1.8052 / 40.89 | S6 |
| 8 | even asphere | -7.52371 | 2.925 | mirror | second mirror (S7), radius 2.2 |
| 9 | even asphere | -71.82522 | 0.169 | air | S8 |
| 10 | even asphere | -7.84643 | 0.99 | 1.5346 / 55.69 | S9 |
| 11 | even asphere | -3.82643 | 0.231 | air | S10 |
| 12 | even asphere | 92.02379 | 1 | 1.5346 / 55.69 | S11 |
| 13 | even asphere | 4.58532 | 0.6 | air | S12 |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S13, glass plate |
| 15 | sphere | infinity | 0.8 | air | S14, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.9673E-04 | 1.08E-05 | -1.2154E-06 | 1.368E-07 | -9.6539E-09 | 4.0759E-10 | -1.0179E-11 | 1.3878E-13 | -7.9553E-16 |
| 2 | 0 | -7.4311E-04 | 2.0448E-05 | 2.4449E-07 | -6.8341E-08 | 3.4981E-09 | -8.3229E-11 | 8.5525E-13 | -1.7604E-15 | 0 |
| 4 | 0.4315 | -6.2381E-04 | 1.6211E-04 | -1.8133E-05 | 1.1252E-06 | -4.0281E-08 | 8.6278E-10 | -1.101E-11 | 7.9096E-14 | -2.2534E-16 |
| 5 | 0.098095 | -1.2121E-04 | 4.2336E-05 | -4.7297E-06 | 2.791E-07 | -9.5413E-09 | 1.9757E-10 | -2.5104E-12 | 2.0368E-14 | -1.0031E-16 |
| 6 | 0.4315 | -6.2381E-04 | 1.6211E-04 | -1.8133E-05 | 1.1252E-06 | -4.0281E-08 | 8.6278E-10 | -1.101E-11 | 7.9096E-14 | -2.2534E-16 |
| 7 | 0 | -7.4311E-04 | 2.0448E-05 | 2.4449E-07 | -6.8341E-08 | 3.4981E-09 | -8.3229E-11 | 8.5525E-13 | -1.7604E-15 | 0 |
| 8 | -0.565 | 7.0435E-04 | -4.4232E-03 | 5.6931E-03 | -4.5018E-03 | 2.2137E-03 | -6.7402E-04 | 1.2367E-04 | -1.2562E-05 | 5.4315E-07 |
| 9 | 0 | -7.4311E-04 | 2.0448E-05 | 2.4449E-07 | -6.8341E-08 | 3.4981E-09 | -8.3229E-11 | 8.5525E-13 | -1.7604E-15 | 0 |
| 10 | 0 | -1.794E-03 | 7.4713E-04 | 9.4977E-03 | -1.0907E-02 | 7.1291E-03 | -3.038E-03 | 7.9411E-04 | -1.1239E-04 | 6.5918E-06 |
| 11 | 0 | -7.2542E-02 | 1.1405E-01 | -1.1683E-01 | 1.0022E-01 | -6.219E-02 | 2.5655E-02 | -6.6246E-03 | 9.6232E-04 | -5.9223E-05 |
| 12 | 0 | -1.3174E-01 | 1.2915E-01 | -1.1688E-01 | 9.8577E-02 | -6.5194E-02 | 2.9471E-02 | -8.383E-03 | 1.3435E-03 | -9.1877E-05 |
| 13 | 0 | -7.1386E-02 | 4.1586E-02 | -3.007E-02 | 2.1124E-02 | -1.1572E-02 | 4.31E-03 | -1.0062E-03 | 1.3206E-04 | -7.4075E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 20.075 | mm | 0.05 | printed | Embodiment 2 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 13) | alone in air | -33.801 | mm | 0.01 | printed | Embodiment 2 in text.md |
| IH | image height | half field 5.635 degrees, distortion included | 2.04 | mm | 0.06 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.006 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- A18 of surface 6 (S5) is printed as 7.9036E-14; the same face (S3) has 7.9096E-14.
- The table was read by an AI from the text of the patent and traced before it was taken.
