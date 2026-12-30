# Folded mirror tele lens for a phone camera, 33.51 mm, f/2.5

- lens: US11428901B2/embodiment-1
- source: US11428901B2
- example: Embodiment 1 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.51
- f_number: 2.5
- half_field_deg: 4.51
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
- Half field: 4.51 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 1.71, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 14.04449 | 2.345 | 1.497 / 81.55 | S1 |
| 2 | even asphere | -34.04927 | -0.429 | air | S2 |
| 3 | sphere | infinity | 3.183 | air | stop |
| 4 | even asphere | -9.74909 | 0.551 | 1.5163 / 64.07 | S3 |
| 5 | even asphere | -14.02595 | -0.551 | mirror | first mirror (S4) |
| 6 | even asphere | -9.74909 | -2.754 | air | S5 |
| 7 | even asphere | -34.04927 | -1.908 | 1.497 / 81.55 | S6 |
| 8 | even asphere | -5.12324 | 1.908 | mirror | second mirror (S7), radius 1.71 |
| 9 | even asphere | -34.04927 | 0.877 | air | S8 |
| 10 | even asphere | -1.69959 | 2.348 | 1.902 / 25.1 | S9 |
| 11 | even asphere | -3.46228 | 0.4 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.32 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -18.705 | 4.118E-04 | -3.725E-05 | 1.2033E-06 | -1.6594E-08 | -1.4839E-09 | 8.9846E-11 | -2.2322E-12 | 2.7731E-14 | -1.4051E-16 |
| 2 | 4.5554 | -5.1446E-04 | 1.4524E-05 | -6.4425E-07 | 1.5148E-08 | -2.0507E-10 | 1.3745E-12 | -1.4356E-16 | 1.9717E-16 | -2.3403E-18 |
| 4 | -0.4782 | -6.3653E-05 | 2.6534E-05 | -1.1628E-06 | 3.1736E-08 | -4.8642E-10 | 5.0752E-12 | -4.536E-14 | -3.1427E-16 | 8.4028E-18 |
| 5 | 0.26971 | -1.0188E-05 | -3.3581E-07 | 3.3776E-07 | -3.1263E-08 | 1.4394E-09 | -3.8641E-11 | 6.2039E-13 | -5.6159E-15 | 2.2171E-17 |
| 6 | -0.4782 | -6.3653E-05 | 2.6534E-05 | -1.1628E-06 | 3.1736E-08 | -4.8642E-10 | 5.0752E-12 | -4.536E-14 | -3.1427E-16 | 8.4028E-18 |
| 7 | 4.5554 | -5.1446E-04 | 1.4524E-05 | -6.4425E-07 | 1.5148E-08 | -2.0507E-10 | 1.3745E-12 | -1.4356E-16 | 1.9717E-16 | -2.3403E-18 |
| 8 | 2.5237 | -2.1773E-03 | 2.3894E-03 | -7.3501E-03 | 1.0175E-02 | -7.7121E-03 | 3.4667E-03 | -9.1682E-04 | 1.3152E-04 | -7.8709E-06 |
| 9 | 4.5554 | -5.1446E-04 | 1.4524E-05 | -6.4425E-07 | 1.5148E-08 | -2.0507E-10 | 1.3745E-12 | -1.4356E-16 | 1.9717E-16 | -2.3403E-18 |
| 10 | 0.21287 | 1.7264E-02 | -6.3551E-02 | 2.1153E-01 | -3.9169E-01 | 4.5433E-01 | -3.3212E-01 | 1.4898E-01 | -3.7462E-02 | 4.0642E-03 |
| 11 | -0.88523 | -8.1997E-03 | 5.8728E-04 | 4.9331E-04 | -4.8817E-04 | 2.0691E-04 | -5.1756E-05 | 7.7484E-06 | -6.4244E-07 | 2.2733E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 33.51 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -10.049 | mm | 0.01 | printed | Embodiment 1 in text.md |
| IH | image height | half field 4.51 degrees, distortion included | 2.619 | mm | 0.06 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.003 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- K of surface 8 (S7) is printed as 1.5237. With 2.5237 the beams meet; with the printed value they
  miss by 0.08 mm (rms).
- A6 of surface 9 (S8) is printed as 1.4624E-05; the same face stands two more times in the table
  with 1.4524E-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
