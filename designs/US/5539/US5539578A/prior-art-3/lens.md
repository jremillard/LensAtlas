# Head-mounted display eyepiece, half mirror at 45 degrees, 33.5 mm

- lens: US5539578A/prior-art-3
- source: US5539578A
- example: Prior art 3 in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.48
- wavelength_um: 0.5876
- reading: AI

## Description

Optics for a display worn on the head, by Olympus. A prism with a curved front and a half mirror
inside, and a cemented lens with a mirror on its back. The face at the display is an asphere. The
focal length is 33.5 mm.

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
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.34 | air | stop, pupil of the eye |
| 2 | sphere | 91.35114 | 16 | 1.51633 / 64.1 |  |
| 3 | sphere | infinity | 17 | 1.51633 / 64.1 | half mirror, reflects here, drawn straight |
| 4 | sphere | -50.81031 | 0.5 | air |  |
| 5 | sphere | -140.90134 | 1.5 | 1.805177 / 25.4 |  |
| 6 | sphere | -9305.57882 | 2.6 | 1.51633 / 64.1 |  |
| 7 | sphere | -151.92998 | -2.6 | mirror | mirror |
| 8 | sphere | -9305.57882 | -1.5 | 1.805177 / 25.4 |  |
| 9 | sphere | -140.90134 | -0.5 | air |  |
| 10 | sphere | -50.81031 | -29 | 1.51633 / 64.1 |  |
| 11 | even asphere | infinity | -5.550034 | air | to the display |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 11 | -1 | -2.52379E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 5.550034 | mm | 1.06 | printed | Prior art 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The path is drawn straight at the half mirror.
  Its angle (between its normal and the axis of the display) is 45 degrees; a flat mirror does not
  change the image on the axis.
- The display stands -1.00 mm from the paraxial focus (6.55 mm behind the last surface). The lens
  "Example 7" of the same patent, which has nearly the same powers, has nearly the same shift, so it
  is meant.
- A comparison lens of the patent with the half mirror at 45 degrees.
- Focal length and field are not printed; the focal length is calculated.
- Two rows of the table are called r_8; the second one is surface 9 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
