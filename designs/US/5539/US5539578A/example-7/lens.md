# Head-mounted display eyepiece, half mirror at 41 degrees, 33.5 mm

- lens: US5539578A/example-7
- source: US5539578A
- example: Example 7 in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.51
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
| 1 | sphere | infinity | 20 | air | stop, pupil of the eye |
| 2 | sphere | 79.40268 | 17 | 1.51633 / 64.1 |  |
| 3 | sphere | infinity | 15 | 1.51633 / 64.1 | half mirror, reflects here, drawn straight |
| 4 | sphere | -55.04852 | 0.5 | air |  |
| 5 | sphere | -140.20084 | 1.5 | 1.805177 / 25.4 |  |
| 6 | sphere | -9305.57882 | 2.6 | 1.51633 / 64.1 |  |
| 7 | sphere | -144.37844 | -2.6 | mirror | mirror |
| 8 | sphere | -9305.57882 | -1.5 | 1.805177 / 25.4 |  |
| 9 | sphere | -140.20084 | -0.5 | air |  |
| 10 | sphere | -55.04852 | -26 | 1.51633 / 64.1 |  |
| 11 | even asphere | infinity | -7 | air | to the display |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 11 | -1 | -1.87498E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 7 | mm | 1.05 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The path is drawn straight at the half mirror.
  Its angle (between its normal and the axis of the display) is 41 degrees; a flat mirror does not
  change the image on the axis.
- The display stands -0.99 mm from the paraxial focus (7.99 mm behind the last surface). The lens
  "Prior art 3" of the same patent, which has nearly the same powers, has nearly the same shift, so
  it is meant.
- The patent tilts the half mirror by less than 45 degrees, so that the display stays clear of the
  head. That is its invention; the lens "Prior art 3" is the same thing at 45 degrees.
- Focal length and field are not printed; the focal length is calculated.
- Two rows of the table are called r_8; the second one is surface 9 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
