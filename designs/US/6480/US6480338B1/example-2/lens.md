# Thin folded eyepiece for a headset, 19 mm, 32 degrees

- lens: US6480338B1/example-2
- source: US6480338B1
- example: Example 2, Table 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: AI

## Description

A very thin eyepiece by Minolta for a display worn on the head. Between a half-silvered flat face
and a half-silvered curved mirror the light runs three times through the same space. That gives a
short lens with a wide field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 25 in front of surface 1.
- Entrance pupil diameter 7.
- Half field: 16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.5 | 1.5168/64.2 | half-silvered flat R1, passed |
| 2 | even asphere | -108.995 | 4 | air |  |
| 3 | even asphere | -40.689 | -4 | mirror | half-silvered mirror R2, reflected |
| 4 | even asphere | -108.995 | -2.5 | 1.5168/64.2 | second pass |
| 5 | sphere | infinity | 2.5 | mirror | R1, reflected |
| 6 | even asphere | -108.995 | 4 | air | third pass |
| 7 | even asphere | -40.689 | 6 | 1.4914/57.82 | R2, passed |
| 8 | sphere | 23.396 | 2.337397 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.4599E-05 | 2.0662E-06 | -1.6844E-08 | 5.0982E-11 |
| 3 | 0 | 3.2069E-05 | -7.2275E-07 | 4.7597E-09 | -1.2507E-11 |
| 4 | 0 | -7.4599E-05 | 2.0662E-06 | -1.6844E-08 | 5.0982E-11 |
| 6 | 0 | -7.4599E-05 | 2.0662E-06 | -1.6844E-08 | 5.0982E-11 |
| 7 | 0 | 3.2069E-05 | -7.2275E-07 | 4.7597E-09 | -1.2507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.076 | printed | Example 2, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The stop is the pupil of the eye.
- The two half-silvered faces stand in the table twice, because the light meets them twice.
- The patent prints epsilon = 1 for the aspheres. That is K = 0 here.
- Ray trace: the field is flat within 0.1 mm of the display in the middle half and within 1 mm at
  the edge.
- The focal length is the printed value fs of Table 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
