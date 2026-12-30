# Thin folded eyepiece for a headset, 12.5 mm, 24 degrees

- lens: US6480338B1/example-4
- source: US6480338B1
- example: Example 4, Table 4, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.5
- half_field_deg: 12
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
- Stop: 12 in front of surface 1.
- Entrance pupil diameter 6.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 59.384 | 3 | 1.4914/57.82 |  |
| 2 | sphere | infinity | 4 | air | half-silvered flat R1, passed |
| 3 | even asphere | -24.373 | -4 | mirror | half-silvered mirror R2, reflected |
| 4 | sphere | infinity | 4 | mirror | R1, reflected |
| 5 | even asphere | -24.373 | 5 | 1.5834/30.23 | R2, passed |
| 6 | sphere | infinity | 0.09444633 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.1243E-05 | -2.9315E-06 | 1.5673E-07 | -2.7763E-09 |
| 3 | 0 | -1.1396E-05 | -7.1647E-07 | 2.2931E-08 | -2.7297E-10 |
| 5 | 0 | -1.1396E-05 | -7.1647E-07 | 2.2931E-08 | -2.7297E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.5 | mm | 0.05 | printed | Example 4, Table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The stop is the pupil of the eye.
- The two half-silvered faces stand in the table twice, because the light meets them twice.
- The patent prints epsilon = 1 for the aspheres. That is K = 0 here.
- Ray trace: the field is flat within 0.2 mm of the display.
- The focal length is the printed value fs of Table 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
