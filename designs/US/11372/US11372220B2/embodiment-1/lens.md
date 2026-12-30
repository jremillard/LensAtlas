# Folded mirror tele lens for a phone camera, 24.5 mm, f/1.75

- lens: US11372220B2/embodiment-1
- source: US11372220B2
- example: Embodiment 1 in text.md
- type: catadioptric camera lens
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 1.75
- half_field_deg: 4.76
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
- Half field: 4.76 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 2.2, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 15.23826 | 3.56 | 1.4959 / 81.65 | S1 |
| 2 | even asphere | -135.80741 | -0.466 | air | S2 |
| 3 | sphere | infinity | 2.099 | air | stop |
| 4 | even asphere | -10.7194 | 0.639 | 1.4959 / 81.65 | S3 |
| 5 | even asphere | -13.08165 | -0.639 | mirror | first mirror (S4) |
| 6 | even asphere | -10.7194 | -1.633 | air | S5 |
| 7 | even asphere | -135.80741 | -2.954 | 1.4959 / 81.65 | S6 |
| 8 | even asphere | -5.22435 | 2.954 | mirror | second mirror (S7), radius 2.2 |
| 9 | even asphere | -135.80741 | 0.4 | air | S8 |
| 10 | even asphere | 5.16188 | 0.819 | 1.5346 / 55.69 | S9 |
| 11 | even asphere | -14.42188 | 0.542 | air | S10 |
| 12 | even asphere | -7.59467 | 0.538 | 1.5346 / 55.69 | S11 |
| 13 | even asphere | 2.1501 | 0.6 | air | S12 |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S13, glass plate |
| 15 | sphere | infinity | 0.267 | air | S14, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.9882E-04 | 9.6686E-06 | -1.109E-06 | 8.969E-08 | -4.302E-09 | 1.2505E-10 | -2.1479E-12 | 2.0158E-14 | -8.0755E-17 |
| 2 | 0 | -8.22E-04 | -7.6322E-08 | 1.3138E-06 | -8.2141E-08 | 2.9243E-09 | -5.678E-11 | 5.4307E-13 | -1.9608E-15 | 0 |
| 4 | 0.63355 | -5.6827E-04 | 1.5955E-04 | -1.8191E-05 | 1.1276E-06 | -4.0156E-08 | 8.6093E-10 | -1.1123E-11 | 8.0872E-14 | -2.5602E-16 |
| 5 | -0.19425 | -1.0691E-04 | 4.2839E-05 | -4.7389E-06 | 2.7817E-07 | -9.5363E-09 | 1.9831E-10 | -2.4734E-12 | 1.7045E-14 | -4.9621E-17 |
| 6 | 0.63355 | -5.6827E-04 | 1.5955E-04 | -1.8191E-05 | 1.1276E-06 | -4.0156E-08 | 8.6093E-10 | -1.1123E-11 | 8.0872E-14 | -2.5602E-16 |
| 7 | 0 | -8.22E-04 | -7.6322E-08 | 1.3138E-06 | -8.2141E-08 | 2.9243E-09 | -5.678E-11 | 5.4307E-13 | -1.9608E-15 | 0 |
| 8 | -1.5551 | 4.0822E-04 | -4.2586E-03 | 5.5346E-03 | -4.4716E-03 | 2.2137E-03 | -6.7402E-04 | 1.2367E-04 | -1.2562E-05 | 5.4315E-07 |
| 9 | 0 | -8.22E-04 | -7.6322E-08 | 1.3138E-06 | -8.2141E-08 | 2.9243E-09 | -5.678E-11 | 5.4307E-13 | -1.9608E-15 | 0 |
| 10 | 0 | -2.7155E-02 | 3.7329E-02 | -4.9331E-02 | 3.6312E-02 | -1.2371E-02 | 1.6615E-04 | 1.216E-03 | -3.5054E-04 | 3.2072E-05 |
| 11 | 0 | -6.147E-02 | 5.5202E-02 | -6.3484E-02 | 6.1757E-02 | -3.7418E-02 | 1.3538E-02 | -2.796E-03 | 2.8515E-04 | -9.2005E-06 |
| 12 | 0 | -2.8363E-01 | 2.6927E-01 | -2.1879E-01 | 1.7026E-01 | -1.0447E-01 | 4.328E-02 | -1.1156E-02 | 1.6124E-03 | -9.9629E-05 |
| 13 | 0 | -2.6983E-01 | 2.4864E-01 | -2.0038E-01 | 1.2624E-01 | -5.805E-02 | 1.8177E-02 | -3.6366E-03 | 4.1781E-04 | -2.0987E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 24.5 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 13) | alone in air | -7.57 | mm | 0.01 | printed | Embodiment 1 in text.md |
| IH | image height | half field 4.76 degrees, distortion included | 2.04 | mm | 0.06 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.015 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- R4 (surface 5, the first mirror) is printed as 13.08165 without the minus sign. With -13.08165 the
  focal length is 24.49 (printed 24.500) and the image falls on the printed place.
- A14 of surface 5 (S4) is printed as 1.9331E-10. It is 1.9831E-10: of all changes of one digit in
  the terms of this surface it is the only one with which the beams meet.
- The table was read by an AI from the text of the patent and traced before it was taken.
