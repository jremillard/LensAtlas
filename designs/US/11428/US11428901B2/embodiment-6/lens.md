# Folded mirror tele lens for a phone camera, 12.359 mm, f/1.92

- lens: US11428901B2/embodiment-6
- source: US11428901B2
- example: Embodiment 6 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.359
- f_number: 1.92
- half_field_deg: 9.375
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
- Half field: 9.375 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 1.6, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 19.3295 | 2.089 | 1.5831 / 59.46 | S1 |
| 2 | even asphere | -5.53735 | -0.487 | air | S2 |
| 3 | sphere | infinity | 0.878 | air | stop |
| 4 | even asphere | -4.26645 | 0.769 | 1.5831 / 59.46 | S3 |
| 5 | even asphere | -9.2351 | -0.769 | mirror | first mirror (S4) |
| 6 | even asphere | -4.26645 | -0.39 | air | S5 |
| 7 | even asphere | -5.53735 | -1.779 | 1.5831 / 59.46 | S6 |
| 8 | even asphere | -5.66387 | 1.779 | mirror | second mirror (S7), radius 1.6 |
| 9 | even asphere | -5.53735 | 1.261 | air | S8 |
| 10 | even asphere | -1.52561 | 1 | 1.8211 / 24.06 | S9 |
| 11 | even asphere | -3.08272 | 0.3 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.34 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.1881E-03 | 9.6145E-04 | -5.2523E-04 | 1.5944E-04 | -3.1114E-05 | 3.9617E-06 | -3.1093E-07 | 1.3502E-08 | -2.4743E-10 |
| 2 | 0 | -4.2695E-03 | 5.3701E-03 | -2.2285E-03 | 5.6058E-04 | -8.9061E-05 | 9.0848E-06 | -5.6653E-07 | 1.9359E-08 | -2.7986E-10 |
| 4 | 0 | -4.703E-03 | 8.7957E-03 | -3.8302E-03 | 1.0587E-03 | -1.9436E-04 | 2.3843E-05 | -1.8739E-06 | 8.5087E-08 | -1.7011E-09 |
| 5 | 0 | -8.5027E-04 | 8.3391E-04 | -2.8657E-04 | 5.9657E-05 | -8.2392E-06 | 7.6141E-07 | -4.5423E-08 | 1.5738E-09 | -2.4001E-11 |
| 6 | 0 | -4.703E-03 | 8.7957E-03 | -3.8302E-03 | 1.0587E-03 | -1.9436E-04 | 2.3843E-05 | -1.8739E-06 | 8.5087E-08 | -1.7011E-09 |
| 7 | 0 | -4.2695E-03 | 5.3701E-03 | -2.2285E-03 | 5.6058E-04 | -8.9061E-05 | 9.0848E-06 | -5.6653E-07 | 1.9359E-08 | -2.7986E-10 |
| 8 | 0 | -9.271E-03 | 1.7012E-02 | -3.0586E-02 | 3.5186E-02 | -2.5992E-02 | 1.2246E-02 | -3.5431E-03 | 5.6984E-04 | -3.8488E-05 |
| 9 | 0 | -4.2695E-03 | 5.3701E-03 | -2.2285E-03 | 5.6058E-04 | -8.9061E-05 | 9.0848E-06 | -5.6653E-07 | 1.9359E-08 | -2.7986E-10 |
| 10 | 0 | 3.304E-02 | -1.344E-01 | 5.9317E-01 | -1.2446E+00 | 1.5393E+00 | -1.1614E+00 | 5.2635E-01 | -1.3167E-01 | 1.4003E-02 |
| 11 | 0 | -2.271E-02 | 2.2452E-02 | -8.8455E-03 | -3.2092E-03 | 5.9378E-03 | -3.2581E-03 | 9.2485E-04 | -1.3673E-04 | 8.3311E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 12.359 | mm | 0.05 | printed | Embodiment 6 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -5.178 | mm | 0.01 | printed | Embodiment 6 in text.md |
| IH | image height | half field 9.375 degrees, distortion included | 2.056 | mm | 0.06 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.006 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
