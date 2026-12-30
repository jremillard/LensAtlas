# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-11
- source: US6243207B1
- example: Equations (22) in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.112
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
- Stop: 35 in front of surface 1.
- Entrance pupil diameter: 4.
- Half field: 20.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.74873 | 16.817964 | 1.648512 / 49.6557 | element 1 |
| 2 | -41.34616 | 3 | 1.755 / 27.6 | element 2 |
| 3 | 540.21774 | 0.1 | air |  |
| 4 | 37.57345 | 13.547257 | 1.487 / 70.4 | element 3 |
| 5 | 209.85729 | 21.708479 | air |  |
| 6 | 26.83056 | 8.66203 | 1.62 / 60.3 | element 4 |
| 7 | 130.4007 | 7.16427 | air |  |
| 8 | -30.19076 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 32.73832 | 1.003486 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | -5.94804E-05 | 6.0008E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (22) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- a_42 is printed as 0.594804 x 10^-4 and b_42 as -0.600080 x 10^-8. Used here: both with the other
  sign. The patent sets a_42 = (k_42/f)^3 with k_42 = -1.8, which is -0.5948 x 10^-4. With plus the
  rays at 14 degrees miss the last surface. With the changed sign of b_42 a pencil at 20.4 degrees
  is 0.008 mm wide at the screen, with the printed one 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
