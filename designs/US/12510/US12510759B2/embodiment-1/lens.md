# Headset eyepiece, 3 elements, 17.708 mm

- lens: US12510759B2/embodiment-1
- source: US12510759B2
- example: Embodiment 1, in text.md
- type: headset eyepiece
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.708
- f_number: not given
- half_field_deg: 44.865
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by AAC Optics from the patent "Optical system". It has 3 elements and four
aspheric surfaces; two of the elements are cemented. The focal length is 17.708 mm, with a half
field of 44.865 degrees. The light is reflected twice between a half mirror and a reflecting
polarizer, so the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 4 mm diameter at the stop.
- Half field: 44.865 degrees.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | even asphere | -66.141 | 1.709 | 1.658 / 21.002678 | element 1 |
| 3 | sphere | infinity | 0.05 | 1.544 / 56.276843 | cement layer |
| 4 | sphere | infinity | 7.732 | 1.544 / 56.276843 | element 2 |
| 5 | even asphere | -36.098 | -7.732 | mirror | half mirror |
| 6 | sphere | infinity | -0.05 | 1.544 / 56.276843 | cement layer, passed again |
| 7 | sphere | infinity | -1.709 | 1.658 / 21.002678 | element 1, passed again |
| 8 | even asphere | -66.141 | 1.709 | mirror | reflecting polarizer |
| 9 | sphere | infinity | 0.05 | 1.544 / 56.276843 | cement layer, passed again |
| 10 | sphere | infinity | 7.732 | 1.544 / 56.276843 | element 2, passed again |
| 11 | even asphere | -36.098 | 0.451 | air |  |
| 12 | even asphere | -25317.737 | 3.667 | 1.658 / 21.002678 | element 3 |
| 13 | even asphere | -127.332 | 1.877 | air | to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -24.255 | 2.3526E-06 | 1.9088E-07 | -4.3668E-09 | 4.2879E-11 | -2.4478E-13 | 9.0439E-16 | -2.2367E-18 | 3.6848E-21 | -3.8819E-24 | 2.3646E-27 | -6.3282E-31 |
| 5 | -2.8202 | -4.384E-06 | 7.7079E-08 | -1.2972E-09 | 1.2846E-11 | -8.8461E-14 | 4.2863E-16 | -1.4217E-18 | 3.1324E-21 | -4.3605E-24 | 3.4632E-27 | -1.1957E-30 |
| 8 | -24.255 | 2.3526E-06 | 1.9088E-07 | -4.3668E-09 | 4.2879E-11 | -2.4478E-13 | 9.0439E-16 | -2.2367E-18 | 3.6848E-21 | -3.8819E-24 | 2.3646E-27 | -6.3282E-31 |
| 11 | -2.8202 | -4.384E-06 | 7.7079E-08 | -1.2972E-09 | 1.2846E-11 | -8.8461E-14 | 4.2863E-16 | -1.4217E-18 | 3.1324E-21 | -4.3605E-24 | 3.4632E-27 | -1.1957E-30 |
| 12 | -84.259 | 3.0616E-04 | -1.1063E-05 | 1.9924E-07 | -2.0475E-09 | 1.3004E-11 | -5.2762E-14 | 1.3531E-16 | -2.0253E-19 | 1.3586E-22 | 1.4478E-29 | 3.9623E-32 |
| 13 | 44.755 | 1.9656E-05 | -2.3669E-06 | 7.4835E-08 | -1.1419E-09 | 1.0092E-11 | -5.4931E-14 | 1.8389E-16 | -3.4888E-19 | 2.8656E-22 | -2.3768E-29 | -2.2232E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.708 | mm | 0.0708 | printed | lens table of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light starts at the eye pupil (surface 1), passes the first two lenses three times and is
  reflected at R4 and at R1. Between the two reflections the distances are negative.
- Printed focal lengths of the single lenses: -99.831, 66.169 and 192.992 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
