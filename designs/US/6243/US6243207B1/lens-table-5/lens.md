# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-5
- source: US6243207B1
- example: Equations (14) in text.md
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
| 1 | 47.66856 | 21.334572 | 1.555536 / 62.2144 | element 1 |
| 2 | -43.6609 | 3 | 1.751888 / 30.9106 | element 2 |
| 3 | 7046.41554 | 0.1 | air |  |
| 4 | 35.63434 | 25 | 1.487 / 70.4 | element 3 |
| 5 | -881.17596 | 7.125332 | air |  |
| 6 | 27.02964 | 5.467799 | 1.487 / 70.4 | element 4 |
| 7 | 60.81379 | 8.495934 | air | asphere |
| 8 | -25.696 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 300.82749 | 1.498171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | -7.43508E-06 | 6.77046E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (14) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- b_32 is printed as "=-0.677046 x 10^-7". Used here: plus. With minus a pencil of 4 mm at 20.4
  degrees is 2.6 mm wide at the screen, with plus 0.04 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
