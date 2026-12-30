# Folded mirror tele lens for a phone camera, 12.359 mm, f/1.9

- lens: US11428901B2/embodiment-2
- source: US11428901B2
- example: Embodiment 2 in text.md
- type: catadioptric camera lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.359
- f_number: 1.9
- half_field_deg: 9.305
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
- Half field: 9.305 degrees.
- Obscuration: the second mirror in the middle of the first lens has a radius of 1.6, as printed.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 20.96099 | 1.583 | 1.5831 / 59.39 | S1 |
| 2 | even asphere | -5.77066 | -0.401 | air | S2 |
| 3 | sphere | infinity | 0.928 | air | stop |
| 4 | even asphere | -4.16758 | 0.8 | 1.5831 / 59.39 | S3 |
| 5 | even asphere | -8.97747 | -0.8 | mirror | first mirror (S4) |
| 6 | even asphere | -4.16758 | -0.526 | air | S5 |
| 7 | even asphere | -5.77066 | -1.306 | 1.5831 / 59.39 | S6 |
| 8 | even asphere | -6.31321 | 1.306 | mirror | second mirror (S7), radius 1.6 |
| 9 | even asphere | -5.77066 | 1.8 | air | S8 |
| 10 | even asphere | -1.80683 | 1 | 1.6895 / 31.02 | S9 |
| 11 | even asphere | -3.15496 | 0.3 | air | S10 |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | S11, glass plate |
| 13 | sphere | infinity | 0.831 | air | S12, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.3128E-03 | 9.9785E-04 | -7.0812E-04 | 2.6363E-04 | -5.9215E-05 | 8.1919E-06 | -6.7009E-07 | 2.9554E-08 | -5.4158E-10 |
| 2 | 0 | -3.9668E-03 | 4.8032E-03 | -2.0838E-03 | 5.5695E-04 | -9.3398E-05 | 9.7226E-06 | -5.7624E-07 | 1.6297E-08 | -1.3571E-10 |
| 4 | 0 | -4.6453E-03 | 8.7778E-03 | -3.8315E-03 | 1.0587E-03 | -1.9435E-04 | 2.3844E-05 | -1.8738E-06 | 8.5091E-08 | -1.7036E-09 |
| 5 | 0 | -9.5305E-04 | 8.3228E-04 | -2.8648E-04 | 5.966E-05 | -8.2388E-06 | 7.613E-07 | -4.542E-08 | 1.5734E-09 | -2.3925E-11 |
| 6 | 0 | -4.6453E-03 | 8.7778E-03 | -3.8315E-03 | 1.0587E-03 | -1.9435E-04 | 2.3844E-05 | -1.8738E-06 | 8.5091E-08 | -1.7036E-09 |
| 7 | 0 | -3.9668E-03 | 4.8032E-03 | -2.0838E-03 | 5.5695E-04 | -9.3398E-05 | 9.7226E-06 | -5.7624E-07 | 1.6297E-08 | -1.3571E-10 |
| 8 | 0 | -3.5413E-03 | -4.8703E-03 | 1.2298E-02 | -1.4883E-02 | 1.0776E-02 | -4.8282E-03 | 1.306E-03 | -1.9503E-04 | 1.236E-05 |
| 9 | 0 | -3.9668E-03 | 4.8032E-03 | -2.0838E-03 | 5.5695E-04 | -9.3398E-05 | 9.7226E-06 | -5.7624E-07 | 1.6297E-08 | -1.3571E-10 |
| 10 | 0 | 2.0491E-02 | 5.1013E-03 | -2.1763E-02 | 4.775E-02 | -6.0494E-02 | 4.7011E-02 | -2.188E-02 | 5.5649E-03 | -5.9124E-04 |
| 11 | 0 | 9.516E-03 | -7.9827E-03 | 1.2157E-02 | -1.2669E-02 | 7.9079E-03 | -2.9855E-03 | 6.6168E-04 | -7.8531E-05 | 3.8092E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 12.359 | mm | 0.05 | printed | Embodiment 2 in text.md |
| f3 | focal length of the lenses behind the mirrors (surfaces 10 to 11) | alone in air | -8.796 | mm | 0.01 | printed | Embodiment 2 in text.md |
| IH | image height | half field 9.305 degrees, distortion included | 2.056 | mm | 0.06 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces S2, S6 and S8 are one face of the first lens, S3 and S5 one face of the second lens. The
  light passes them more than once.
- Checked with 80 percent of the aperture and up to 90 percent of the field, without the hole in the
  middle: the beams meet within 0.016 mm (rms). A change of about one unit in the last printed digit
  of the aspheric terms brings them within 0.002 mm, so the printed digits limit the sharpness, not
  the reading.
- A18 of surface 10 (S9) is printed as 5.5649E-02. It is 5.5649E-03: only then do the beams meet and
  the series ends as in the other examples.
- A14 of surface 9 (S8) is printed as 9.3226E-06; the same face stands two more times in the table
  with 9.7226E-06.
- The table was read by an AI from the text of the patent and traced before it was taken.
