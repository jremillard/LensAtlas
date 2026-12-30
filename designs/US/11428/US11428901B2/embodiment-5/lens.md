# Folded mirror tele lens for a phone camera, 24.905 mm, f/1.95

- lens: US11428901B2/embodiment-5
- source: US11428901B2
- example: Embodiment 5 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.905
- f_number: 1.95
- half_field_deg: 4.665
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
- Half field: 4.665 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 1.823, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 11.42342 | 2.733 | 1.5163 / 64.07 | S1 |
| 2 | even asphere | -89.64793 | -0.326 | air | S2 |
| 3 | sphere | infinity | 2.089 | air | stop |
| 4 | even asphere | -9.05885 | 0.596 | 1.5806 / 60.08 | S3 |
| 5 | even asphere | -11.88089 | -0.596 | mirror | first mirror (S4) |
| 6 | even asphere | -9.05885 | -1.763 | air | S5 |
| 7 | even asphere | -89.64793 | -2.206 | 1.5163 / 64.07 | S6 |
| 8 | even asphere | -5.20986 | 2.206 | mirror | second mirror (S7), radius 1.823 |
| 9 | even asphere | -89.64793 | 0.9 | air | S8 |
| 10 | even asphere | -1.80816 | 1.288 | 1.9019 / 25.1 | S9 |
| 11 | even asphere | -3.49686 | 0.199 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.62 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.529 | -6.2901E-04 | 3.4168E-05 | -3.4702E-06 | 1.4835E-07 | -5.492E-09 | 1.6169E-10 | -3.0181E-12 | 3.1415E-14 | -1.3973E-16 |
| 2 | 30 | -1.4427E-03 | 1.0034E-04 | -8.6991E-06 | 4.1404E-07 | -1.1381E-08 | 1.8342E-10 | -1.5993E-12 | 5.9711E-15 | 2.2069E-19 |
| 4 | -0.03992 | -5.2361E-04 | 1.6401E-04 | -1.5444E-05 | 8.6025E-07 | -2.9107E-08 | 6.1144E-10 | -7.8567E-12 | 5.6898E-14 | -1.7843E-16 |
| 5 | -0.025868 | -9.4519E-05 | 3.2085E-05 | -2.7875E-06 | 1.3755E-07 | -4.3225E-09 | 8.8522E-11 | -1.1437E-12 | 8.4098E-15 | -2.663E-17 |
| 6 | -0.03992 | -5.2361E-04 | 1.6401E-04 | -1.5444E-05 | 8.6025E-07 | -2.9107E-08 | 6.1144E-10 | -7.8567E-12 | 5.6898E-14 | -1.7843E-16 |
| 7 | 30 | -1.4427E-03 | 1.0034E-04 | -8.6991E-06 | 4.1404E-07 | -1.1381E-08 | 1.8342E-10 | -1.5993E-12 | 5.9711E-15 | 2.2069E-19 |
| 8 | 1.52 | -2.811E-03 | -1.1434E-03 | 2.0087E-03 | -2.6024E-03 | 2.0089E-03 | -9.8937E-04 | 3.0362E-04 | -5.2055E-05 | 3.7892E-06 |
| 9 | 30 | -1.4427E-03 | 1.0034E-04 | -8.6991E-06 | 4.1404E-07 | -1.1381E-08 | 1.8342E-10 | -1.5993E-12 | 5.9711E-15 | 2.2069E-19 |
| 10 | -0.31031 | -2.6792E-02 | 6.294E-02 | -2.1601E-01 | 4.0099E-01 | -4.539E-01 | 3.1688E-01 | -1.3275E-01 | 3.0474E-02 | -2.9338E-03 |
| 11 | -0.583 | -1.6255E-02 | -8.2956E-04 | 2.6795E-03 | -3.0682E-03 | 2.0902E-03 | -8.7099E-04 | 2.1654E-04 | -2.9477E-05 | 1.6888E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 24.905 | mm | 0.05 | printed | Embodiment 5 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -6.505 | mm | 0.01 | printed | Embodiment 5 in text.md |
| IH | image height | half field 4.665 degrees, distortion included | 2.04 | mm | 0.06 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.004 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
