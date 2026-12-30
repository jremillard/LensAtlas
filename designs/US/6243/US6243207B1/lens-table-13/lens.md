# Eyepiece, 4 elements, 70.704 mm

- lens: US6243207B1/lens-table-13
- source: US6243207B1
- example: Equations (25) in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70.704
- half_field_deg: 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display that the user looks into without wearing it. It shows a virtual image and
has a large distance to the eye, so that the image stays sharp when the eye moves by 9 mm. The light
is followed from the eye to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 40 in front of surface 1.
- Entrance pupil diameter: 4.
- Half field: 20.4 degrees.
- Image: a sphere with the radius -75, at the printed distance of about 40 behind the last surface.
  It is the image that a projector makes on a curved screen.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.0738 | 21.596783 | 1.540033 / 65.3863 | element 1, asphere |
| 2 | -45.97502 | 16.930953 | 1.744445 / 43.5917 | element 2 |
| 3 | -82.60234 | 1 | air |  |
| 4 | 90.60758 | 3 | 1.746911 / 38.3455 | element 3 |
| 5 | 30.31965 | 17.472265 | 1.487 / 70.4 | element 4 |
| 6 | -7038.46034 | 40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -9.70425E-07 | -1.34184E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70.704 | mm | 0.283 | printed | Equations (25) in text.md |
| bf | paraxial focus from the last surface |  | 40 | mm | 0.424224 | printed | Equations (25) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
