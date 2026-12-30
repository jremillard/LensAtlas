# Folded mirror tele lens for a phone camera, 15.728 mm, f/1.92

- lens: US11428901B2/embodiment-3
- source: US11428901B2
- example: Embodiment 3 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.728
- f_number: 1.92
- half_field_deg: 9.28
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
- Half field: 9.28 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 1.93, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 17.03529 | 1.499 | 1.5831 / 59.39 | S1 |
| 2 | even asphere | -16.34165 | 0.076 | air | S2 |
| 3 | sphere | infinity | 1.155 | air | stop |
| 4 | even asphere | -6.88423 | 1.167 | 1.5831 / 59.39 | S3 |
| 5 | even asphere | -11.28599 | -1.167 | mirror | first mirror (S4) |
| 6 | even asphere | -6.88423 | -1.231 | air | S5 |
| 7 | even asphere | -16.34165 | -1.108 | 1.5831 / 59.39 | S6 |
| 8 | even asphere | -8.1711 | 1.108 | mirror | second mirror (S7), radius 1.93 |
| 9 | even asphere | -16.34165 | 2.719 | air | S8 |
| 10 | even asphere | -2.34702 | 1.152 | 1.6889 / 31.16 | S9 |
| 11 | even asphere | -3.14398 | 0.382 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.235 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.7768E-03 | 3.6557E-04 | -1.2275E-04 | 2.6541E-05 | -3.6284E-06 | 3.1446E-07 | -1.6195E-08 | 4.4886E-10 | -5.1551E-12 |
| 2 | 0 | -3.694E-03 | 1.5052E-03 | -3.8254E-04 | 6.2797E-05 | -6.4839E-06 | 4.165E-07 | -1.5174E-08 | 2.6307E-10 | -1.2449E-12 |
| 4 | 0 | -2.8466E-03 | 2.5549E-03 | -7.0037E-04 | 1.1943E-04 | -1.3521E-05 | 1.0199E-06 | -4.9337E-08 | 1.3856E-09 | -1.7242E-11 |
| 5 | 0 | -3.9918E-04 | 2.4547E-04 | -5.3237E-05 | 6.7331E-06 | -5.7194E-07 | 3.2624E-08 | -1.1974E-09 | 2.5378E-11 | -2.3548E-13 |
| 6 | 0 | -2.8466E-03 | 2.5549E-03 | -7.0037E-04 | 1.1943E-04 | -1.3521E-05 | 1.0199E-06 | -4.9337E-08 | 1.3856E-09 | -1.7242E-11 |
| 7 | 0 | -3.694E-03 | 1.5052E-03 | -3.8254E-04 | 6.2797E-05 | -6.4839E-06 | 4.165E-07 | -1.5174E-08 | 2.6307E-10 | -1.2449E-12 |
| 8 | 0 | -4.0883E-03 | 8.3523E-04 | -2.2023E-03 | 3.0374E-03 | -2.3808E-03 | 1.1032E-03 | -3.036E-04 | 4.6046E-05 | -2.9773E-06 |
| 9 | 0 | -3.694E-03 | 1.5052E-03 | -3.8254E-04 | 6.2797E-05 | -6.4839E-06 | 4.165E-07 | -1.5174E-08 | 2.6307E-10 | -1.2449E-12 |
| 10 | 0 | 1.2449E-02 | -1.3765E-02 | 1.5168E-02 | -1.3212E-02 | 7.7252E-03 | -2.8756E-03 | 6.5513E-04 | -8.3411E-05 | 4.5547E-06 |
| 11 | 0 | 1.4513E-02 | -1.4654E-02 | 1.0589E-02 | -5.6628E-03 | 2.007E-03 | -4.5233E-04 | 6.2227E-05 | -4.7643E-06 | 1.556E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 15.728 | mm | 0.05 | printed | Embodiment 3 in text.md |
| IH | image height | half field 9.28 degrees, distortion included | 2.619 | mm | 0.06 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.005 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- A18 of surface 11 (S10) is printed as -4.7643E-03. It is -4.7643E-06: only then do the beams meet.
- The printed focal length of the third lens, f3 = -32.349, does not follow from its radii
  (-32.750). All other values follow, so the printed value is not in the table below.
- The table was read by an AI from the text of the patent and traced before it was taken.
