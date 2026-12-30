# Folded mirror tele lens for a phone camera, 21.384 mm, f/2.2

- lens: US11372220B2/embodiment-3
- source: US11372220B2
- example: Embodiment 3 in text.md
- type: catadioptric camera lens
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.384
- f_number: 2.2
- half_field_deg: 5.395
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
- Half field: 5.395 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 2.2, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 17.22592 | 2.729 | 1.5444 / 55.82 | S1 |
| 2 | even asphere | -65.36814 | -0.038 | air | S2 |
| 3 | sphere | infinity | 1.663 | air | stop |
| 4 | even asphere | -10.54716 | 0.637 | 1.5444 / 55.82 | S3 |
| 5 | even asphere | -12.7411 | -0.637 | mirror | first mirror (S4) |
| 6 | even asphere | -10.54716 | -1.625 | air | S5 |
| 7 | even asphere | -65.36814 | -2.366 | 1.5444 / 55.82 | S6 |
| 8 | even asphere | -6.52935 | 2.366 | mirror | second mirror (S7), radius 2.2 |
| 9 | even asphere | -65.36814 | 2.347 | air | S8 |
| 10 | even asphere | 3.60256 | 0.437 | 1.5346 / 55.69 | S9 |
| 11 | even asphere | 2.47703 | 0.111 | air | S10 |
| 12 | even asphere | 6.46578 | 0.371 | 1.5346 / 55.89 | S11 |
| 13 | even asphere | 5.00895 | 0.6 | air | S12 |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S13, glass plate |
| 15 | sphere | infinity | 0.188 | air | S14, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.8079E-04 | 9.0322E-05 | -1.4149E-05 | 1.4255E-06 | -9.3374E-08 | 4.0455E-09 | -1.1199E-10 | 1.7917E-12 | -1.2534E-14 |
| 2 | 0 | -9.0589E-04 | 8.2078E-05 | -1.0066E-05 | 9.0967E-07 | -4.9543E-08 | 1.6261E-09 | -2.994E-11 | 2.4697E-13 | 0 |
| 4 | -0.10961 | -5.5024E-04 | 1.6376E-04 | -1.8114E-05 | 1.1253E-06 | -4.0355E-08 | 8.6027E-10 | -1.0734E-11 | 9.3909E-14 | -6.9475E-16 |
| 5 | -0.095538 | -1.1009E-04 | 4.2789E-05 | -4.7317E-06 | 2.7834E-07 | -9.5512E-09 | 1.9827E-10 | -2.4533E-12 | 1.9526E-14 | -1.2049E-16 |
| 6 | -0.10961 | -5.5024E-04 | 1.6376E-04 | -1.8114E-05 | 1.1253E-06 | -4.0355E-08 | 8.6027E-10 | -1.0734E-11 | 9.3909E-14 | -6.9475E-16 |
| 7 | 0 | -9.0589E-04 | 8.2078E-05 | -1.0066E-05 | 9.0967E-07 | -4.9543E-08 | 1.6261E-09 | -2.994E-11 | 2.4697E-13 | 0 |
| 8 | -1.5064 | 8.6533E-04 | -4.1759E-03 | 5.5843E-03 | -4.4789E-03 | 2.2182E-03 | -6.7735E-04 | 1.2366E-04 | -1.2432E-05 | 5.4315E-07 |
| 9 | 0 | -9.0589E-04 | 8.2078E-05 | -1.0066E-05 | 9.0967E-07 | -4.9543E-08 | 1.6261E-09 | -2.994E-11 | 2.4697E-13 | 0 |
| 10 | 0 | -3.5216E-02 | -1.5217E-01 | 4.5657E-01 | -7.7265E-01 | 7.3377E-01 | -4.0625E-01 | 1.2903E-01 | -2.167E-02 | 1.489E-03 |
| 11 | 0 | -1.1553E-01 | -3.1943E-02 | 9.4861E-02 | -1.2803E-01 | 9.127E-02 | -3.8888E-02 | 1.0021E-02 | -1.4514E-03 | 9.3397E-05 |
| 12 | 0 | -7.4161E-04 | -3.7707E-01 | 6.8505E-01 | -5.8939E-01 | 2.7766E-01 | -7.3236E-02 | 1.0088E-02 | -5.4614E-04 | -3.5235E-06 |
| 13 | 0 | 5.5303E-02 | -3.5384E-01 | 5.8312E-01 | -4.8864E-01 | 2.4124E-01 | -7.3488E-02 | 1.3603E-02 | -1.4047E-03 | 6.214E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.384 | mm | 0.05 | printed | Embodiment 3 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 13) | alone in air | -12.354 | mm | 0.01 | printed | Embodiment 3 in text.md |
| IH | image height | half field 5.395 degrees, distortion included | 2.04 | mm | 0.06 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.002 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- A10 and A14 of surface 2 (S2) are printed as 9.0987E-07 and 1.6281E-09; the same face stands two
  more times in the table with 9.0967E-07 and 1.6261E-09.
- The table was read by an AI from the text of the patent and traced before it was taken.
