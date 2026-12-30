# Folded mirror tele lens for a phone camera, 21.387 mm, f/1.88

- lens: US11372220B2/embodiment-4
- source: US11372220B2
- example: Embodiment 4 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.387
- f_number: 1.88
- half_field_deg: 5.29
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
- Half field: 5.29 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 2.2, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 17.17695 | 3.478 | 1.5444 / 55.82 | S1 |
| 2 | even asphere | -71.08517 | 0.375 | air | S2 |
| 3 | sphere | infinity | 1.191 | air | stop |
| 4 | even asphere | -11.37815 | 0.831 | 1.5444 / 55.82 | S3 |
| 5 | even asphere | -14.67556 | -0.831 | mirror | first mirror (S4) |
| 6 | even asphere | -11.37815 | -1.566 | air | S5 |
| 7 | even asphere | -71.08517 | -3.138 | 1.5444 / 55.82 | S6 |
| 8 | even asphere | -7.6677 | 3.138 | mirror | second mirror (S7), radius 2.2 |
| 9 | even asphere | -71.08517 | 1.313 | air | S8 |
| 10 | even asphere | 7.16843 | 1 | 1.5346 / 55.69 | S9 |
| 11 | even asphere | 3.27047 | 0.6 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.36 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.3617E-04 | 1.1804E-04 | -1.6882E-05 | 1.3958E-06 | -7.0618E-08 | 2.2221E-09 | -4.2126E-11 | 4.3928E-13 | -1.9302E-15 |
| 2 | 0 | -9.2119E-04 | 1.3671E-04 | -2.0129E-05 | 1.7913E-06 | -9.389E-08 | 2.9184E-09 | -4.9705E-11 | 3.6214E-13 | 0 |
| 4 | -0.69359 | -4.8424E-04 | 1.6302E-04 | -1.8095E-05 | 1.1263E-06 | -4.0384E-08 | 8.5572E-10 | -1.092E-11 | 9.068E-14 | -5.0725E-16 |
| 5 | -0.18369 | -1.0583E-04 | 4.3606E-05 | -4.7314E-06 | 2.778E-07 | -9.5805E-09 | 1.9744E-10 | -2.4829E-12 | 2.0019E-14 | -1.0246E-16 |
| 6 | -0.69359 | -4.8424E-04 | 1.6302E-04 | -1.8095E-05 | 1.1263E-06 | -4.0384E-08 | 8.5572E-10 | -1.092E-11 | 9.068E-14 | -5.0725E-16 |
| 7 | 0 | -9.2119E-04 | 1.3671E-04 | -2.0129E-05 | 1.7913E-06 | -9.389E-08 | 2.9184E-09 | -4.9705E-11 | 3.6214E-13 | 0 |
| 8 | 0.67416 | 4.3696E-04 | -3.8076E-03 | 5.4419E-03 | -4.4781E-03 | 2.2144E-03 | -6.7402E-04 | 1.2367E-04 | -1.2562E-05 | 5.4315E-07 |
| 9 | 0 | -9.2119E-04 | 1.3671E-04 | -2.0129E-05 | 1.7913E-06 | -9.389E-08 | 2.9184E-09 | -4.9705E-11 | 3.6214E-13 | 0 |
| 10 | 0 | -1.0628E-02 | -3.9146E-02 | 6.3655E-02 | -6.165E-02 | 3.7779E-02 | -1.4695E-02 | 3.5115E-03 | -4.6949E-04 | 2.6866E-05 |
| 11 | 0 | -2.1578E-02 | -9.4905E-03 | 1.1019E-02 | -6.5575E-03 | 2.2129E-03 | -3.6373E-04 | 5.1476E-07 | 8.5376E-06 | -8.6063E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.387 | mm | 0.05 | printed | Embodiment 4 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -12.355 | mm | 0.01 | printed | Embodiment 4 in text.md |
| IH | image height | half field 5.29 degrees, distortion included | 2.04 | mm | 0.06 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.003 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- The Abbe number of the glass plate is printed as 84.17; in the other examples it is 64.17, that of
  BK7. Taken as 64.17.
- The table was read by an AI from the text of the patent and traced before it was taken.
